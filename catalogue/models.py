from __future__ import annotations

import uuid
from datetime import date, datetime
from decimal import Decimal

from django.conf import settings
from django.contrib.auth.models import User
from django.db import models


class Record(models.Model):
    id: models.UUIDField[uuid.UUID, uuid.UUID] = models.UUIDField(
        primary_key=True, default=uuid.uuid4, editable=False
    )

    class Meta:
        abstract = True


class Organization(Record):
    name: models.CharField[str, str] = models.CharField(max_length=160)
    official_url: models.URLField[str, str] = models.URLField(max_length=500)


class Product(Record):
    provider: models.ForeignKey[Organization, Organization] = models.ForeignKey(
        Organization, on_delete=models.PROTECT
    )
    name: models.CharField[str, str] = models.CharField(max_length=160)
    slug: models.SlugField[str, str] = models.SlugField(max_length=160, unique=True)
    official_url: models.URLField[str, str] = models.URLField(max_length=500)


class Plan(Record):
    product: models.ForeignKey[Product, Product] = models.ForeignKey(
        Product, on_delete=models.PROTECT
    )
    name: models.CharField[str, str] = models.CharField(max_length=160)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["product", "name"], name="unique_plan_name")
        ]


class Source(Record):
    url: models.URLField[str, str] = models.URLField(max_length=500, unique=True)


class PriceRevision(Record):
    class State(models.TextChoices):
        DRAFT = "draft"
        REVIEWED = "reviewed"
        PUBLISHED = "published"
        SUPERSEDED = "superseded"
        REJECTED = "rejected"

    plan: models.ForeignKey[Plan, Plan] = models.ForeignKey(
        Plan, on_delete=models.PROTECT
    )
    source: models.ForeignKey[Source, Source] = models.ForeignKey(
        Source, on_delete=models.PROTECT
    )
    observed_on: models.DateField[date, date] = models.DateField()
    amount: models.DecimalField[Decimal, Decimal] = models.DecimalField(
        max_digits=24, decimal_places=12
    )
    currency: models.CharField[str, str] = models.CharField(max_length=3)
    unit: models.CharField[str, str] = models.CharField(max_length=64)
    interval: models.CharField[str, str] = models.CharField(max_length=32, blank=True)
    region: models.CharField[str, str] = models.CharField(max_length=32, blank=True)
    reason: models.CharField[str, str] = models.CharField(max_length=500)
    state: models.CharField[str, str] = models.CharField(
        max_length=12, choices=State.choices, default=State.DRAFT
    )
    author: models.ForeignKey[User, User] = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="+"
    )
    created_at: models.DateTimeField[datetime, datetime] = models.DateTimeField(
        auto_now_add=True
    )
    reviewed_at: models.DateTimeField[datetime | None, datetime | None] = (
        models.DateTimeField(null=True, blank=True)
    )
    decision_reason: models.CharField[str, str] = models.CharField(
        max_length=500, blank=True
    )
    published_at: models.DateTimeField[datetime | None, datetime | None] = (
        models.DateTimeField(null=True, blank=True)
    )
    previous: models.ForeignKey[PriceRevision | None, PriceRevision | None] = (
        models.ForeignKey(
            "self", null=True, blank=True, on_delete=models.PROTECT, related_name="+"
        )
    )

    @property
    def display_amount(self) -> str:
        amount = format(self.amount, "f")
        return amount.rstrip("0").rstrip(".") if "." in amount else amount

    class Meta:
        permissions = [
            ("review_price", "Can review a price"),
            ("publish_price", "Can publish a reviewed price"),
        ]
        constraints = [
            models.CheckConstraint(
                condition=models.Q(amount__gte=0), name="price_valid"
            ),
            models.UniqueConstraint(
                fields=["plan"],
                condition=models.Q(state="published"),
                name="one_current_price",
            ),
            models.UniqueConstraint(
                fields=["plan"],
                condition=models.Q(state__in=["draft", "reviewed"]),
                name="one_pending_price",
            ),
        ]
