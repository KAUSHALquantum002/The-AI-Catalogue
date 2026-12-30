"""One-time local publication of the two owner-reviewed TASK-0012 prices."""

import os
import secrets
import sys
from getpass import getpass

import django
from django.core.exceptions import (
    ImproperlyConfigured,
    PermissionDenied,
    ValidationError,
)
from django.core.management import call_command
from django.core.management.base import CommandError
from django.db import DatabaseError, connection, transaction
from django.utils import timezone

from catalogue.hosting import neon_database


@transaction.atomic
def publish_prices() -> None:
    from django.contrib.auth.models import User

    from catalogue import editorial
    from catalogue.management.commands.provision_owner import OwnerPasswordError
    from catalogue.models import Organization, Plan, PriceRevision, Product, Source
    from catalogue.views import PlanForm, PriceForm

    # Serialize first runs and check again inside the transaction on retries.
    with connection.cursor() as cursor:
        cursor.execute(
            "SELECT pg_advisory_xact_lock(hashtext('catalogue:first-prices'))"
        )
    if any(
        model.objects.exists()
        for model in (Organization, Product, Plan, Source, PriceRevision)
    ):
        raise SystemExit(
            "Catalogue already contains records. Check the homepage before retrying."
        )
    if User.objects.count() > 1:
        raise SystemExit("Expected one solo owner. Check the database target.")
    owner = User.objects.first()
    if owner is not None:
        if not owner.check_password(getpass("Catalogue owner password: ")):
            raise SystemExit("Owner authentication failed.")
    else:
        print("Choose a new catalogue password of at least 12 characters.")
        while True:
            try:
                call_command("provision_owner", "owner")
            except OwnerPasswordError as error:
                print(f"{error} Try again or press Ctrl+C to cancel.")
            except CommandError as error:
                raise SystemExit(f"Owner setup failed. {error}") from None
            else:
                break
        owner = User.objects.get()

    entries = [
        (
            {
                "provider_name": "GitHub",
                "provider_url": "https://github.com/",
                "product_name": "GitHub Copilot",
                "product_url": "https://github.com/features/copilot",
                "slug": "github-copilot",
                "plan_name": "Business",
            },
            {
                "amount": "19",
                "unit": "granted seat",
                "interval": "month",
                "source_url": "https://docs.github.com/en/copilot/get-started/plans",
                "reason": "Record the monthly base charge for one granted seat.",
            },
        ),
        (
            {
                "provider_name": "OpenAI",
                "provider_url": "https://openai.com/",
                "product_name": "GPT-Live-Transcribe",
                "product_url": "https://developers.openai.com/api/docs/models/gpt-live-transcribe",
                "slug": "gpt-live-transcribe",
                "plan_name": "Realtime transcription",
            },
            {
                "amount": "0.017",
                "unit": "minute of live audio",
                "source_url": "https://developers.openai.com/api/docs/models/gpt-live-transcribe",
                "reason": "Record the usage rate for live transcription.",
            },
        ),
    ]
    pending = []
    for plan_data, price_data in entries:
        plan_form = PlanForm(plan_data)
        price_form = PriceForm(
            {**price_data, "currency": "USD", "observed_on": "2026-12-30"}
        )
        if not plan_form.is_valid() or not price_form.is_valid():
            raise SystemExit(
                "Price or plan validation failed. Check the TASK-0012 evidence."
            )
        draft = price_form.save(commit=False)
        if timezone.localdate() - draft.observed_on >= editorial.PRICE_REVIEW_WINDOW:
            raise SystemExit(
                "The source checks are stale. Refresh both before publishing."
            )
        plan = plan_form.register(owner)
        editorial.save_draft(
            owner, plan.id, draft, price_form.cleaned_data["source_url"], None
        )
        editorial.review(
            owner,
            plan.id,
            draft.id,
            "Owner reviewed source and scope in TASK-0012.",
            approve=True,
        )
        pending.append((plan.id, draft.id))
        interval = f" per {draft.interval}" if draft.interval else ""
        print(
            f"{plan.product.name} · {plan.name} · "
            f"USD {draft.display_amount} per {draft.unit}{interval}"
        )
        print(f"Source observed {draft.observed_on}: {draft.source.url}")

    if input("Type publish to confirm both reviewed prices: ") != "publish":
        raise SystemExit("Cancelled. Transaction rolled back.")
    for plan_id, revision_id in pending:
        editorial.publish(owner, plan_id, revision_id)


def main() -> None:
    if not sys.stdin.isatty() or not sys.stdout.isatty() or os.environ.get("VERCEL"):
        raise SystemExit("Use an interactive local terminal.")
    url = getpass("Direct Neon connection URL (hidden): ").strip()
    database = neon_database(url)
    if "-pooler." in str(database["HOST"]):
        raise SystemExit("Disable connection pooling in Neon and copy the direct URL.")
    os.environ.update(
        DJANGO_SETTINGS_MODULE="catalogue.settings",
        DJANGO_SECRET_KEY=secrets.token_urlsafe(48),
        VERCEL="1",
        VERCEL_ENV="production",
        VERCEL_URL="localhost",
        DATABASE_URL=url,
    )
    django.setup()
    call_command("migrate", check_unapplied=True, interactive=False, verbosity=0)
    print("Target:", database["HOST"], "Database:", database["NAME"])
    print("Check the AI-Cat production branch, owner access and Neon recovery window.")
    if input("Type AI-Cat to confirm the target and recovery settings: ") != "AI-Cat":
        raise SystemExit("Cancelled before writing.")
    publish_prices()
    print("Both prices committed. Check https://aicatneon.vercel.app/")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        raise SystemExit("Cancelled. Check the homepage before retrying.") from None
    except DatabaseError as error:
        state = getattr(error.__cause__, "sqlstate", None)
        if state == "42501":
            raise SystemExit(
                "The database role lacks permission to write the records."
            ) from None
        if state in ("42P01", "42703"):
            raise SystemExit(
                "The catalogue schema is incomplete. Check the target."
            ) from None
        raise SystemExit(
            "Database operation failed. Check the homepage before retrying."
        ) from None
    except (
        ImproperlyConfigured,
        ValidationError,
        PermissionDenied,
        CommandError,
    ):
        raise SystemExit(
            "Publication failed. Check the target, migrations and owner access."
        ) from None
