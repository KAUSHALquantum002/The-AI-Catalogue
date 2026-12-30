from getpass import getpass

from django.contrib.auth.models import Permission, User
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.core.management.base import BaseCommand, CommandError, CommandParser
from django.db import transaction


class OwnerPasswordError(CommandError):
    """A rejected password can be retried before any account is saved."""


class Command(BaseCommand):
    help = "Create the sole catalogue editor in a new local database."

    def add_arguments(self, parser: CommandParser) -> None:
        parser.add_argument("username")

    @transaction.atomic
    def handle(self, *args: object, **options: str) -> None:
        if User.objects.exists():
            raise CommandError("This database already has an account.")
        owner = User(username=options["username"])
        password = getpass("Owner password: ")
        if not password:
            raise OwnerPasswordError("Enter a non-empty catalogue password.")
        if password != getpass("Confirm password: "):
            raise OwnerPasswordError("The two passwords did not match.")
        try:
            owner.full_clean(exclude=["password"])
        except ValidationError as error:
            raise CommandError("; ".join(error.messages)) from error
        try:
            validate_password(password, owner)
        except ValidationError as error:
            raise OwnerPasswordError(" ".join(error.messages)) from error
        permissions = Permission.objects.filter(
            content_type__app_label="catalogue",
            codename__in=[
                "view_plan",
                "add_plan",
                "add_organization",
                "add_product",
                "view_pricerevision",
                "add_pricerevision",
                "change_pricerevision",
                "review_price",
                "publish_price",
            ],
        )
        if permissions.count() != 9:
            raise CommandError("The database is missing catalogue permissions.")
        owner.set_password(password)
        owner.save()
        owner.user_permissions.set(permissions)
        self.stdout.write("Owner account created.")
