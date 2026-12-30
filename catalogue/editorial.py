from datetime import timedelta
from uuid import UUID

from django.contrib.auth.models import User
from django.core.exceptions import PermissionDenied, ValidationError
from django.db import transaction
from django.utils import timezone

from .models import Organization, Plan, PriceRevision, Product, Source

State = PriceRevision.State
PRICE_REVIEW_WINDOW = timedelta(days=30)


def published_prices() -> list[PriceRevision]:
    return list(
        PriceRevision.objects.filter(state=State.PUBLISHED)
        .select_related("plan__product__provider", "source")
        .order_by("plan__product__name", "plan__name", "id")[:30]
    )


def require_permission(owner: User, permission: str) -> None:
    if not owner.is_active or not owner.has_perm(f"catalogue.{permission}"):
        raise PermissionDenied


def current_price(plan: Plan) -> PriceRevision | None:
    return PriceRevision.objects.filter(plan=plan, state=State.PUBLISHED).first()


def pending_price(plan: Plan) -> PriceRevision | None:
    return PriceRevision.objects.filter(
        plan=plan, state__in=[State.DRAFT, State.REVIEWED]
    ).first()


@transaction.atomic
def register_plan(
    owner: User, provider: Organization, product: Product, plan: Plan
) -> Plan:
    for permission in ("add_organization", "add_product", "add_plan"):
        require_permission(owner, permission)
    provider.full_clean()
    existing = Organization.objects.filter(official_url=provider.official_url).first()
    if existing and existing.name != provider.name:
        raise ValidationError("This provider URL already belongs to another name.")
    if existing is None:
        provider.save()
    product.provider = existing or provider
    match = Product.objects.filter(slug=product.slug).first()
    if match:
        if (
            match.name != product.name
            or match.official_url != product.official_url
            or match.provider != product.provider
        ):
            raise ValidationError("The slug already belongs to a different product.")
    else:
        product.full_clean()
        product.save()
    plan.product = match or product
    plan.full_clean()
    plan.save()
    return plan


@transaction.atomic
def save_draft(
    owner: User,
    plan_id: UUID,
    draft: PriceRevision,
    source_url: str,
    replaces: UUID | None,
) -> None:
    require_permission(owner, "add_pricerevision")
    plan = Plan.objects.select_for_update().get(pk=plan_id)
    pending = pending_price(plan)
    if (pending.id if pending else None) != replaces:
        raise ValidationError("This draft changed. Reload the plan before editing.")
    if pending:
        require_permission(owner, "change_pricerevision")
        if pending.author != owner:
            raise PermissionDenied
        pending.state = State.REJECTED
        if not pending.decision_reason:
            pending.decision_reason = "Replaced by a new draft."
        pending.save(update_fields=["state", "decision_reason"])
    draft.plan = plan
    draft.author = owner
    draft.source, _ = Source.objects.get_or_create(url=source_url)
    draft.previous = current_price(plan)
    draft.state = State.DRAFT
    draft.full_clean()
    draft.save(force_insert=True)


def locked_revision(owner: User, plan_id: UUID, revision_id: UUID) -> PriceRevision:
    plan = Plan.objects.select_for_update().get(pk=plan_id)
    revision = pending_price(plan)
    if not revision or revision.id != revision_id:
        raise ValidationError("The revision is no longer pending. Reload the plan.")
    if revision.author != owner:
        raise PermissionDenied
    return revision


@transaction.atomic
def review(
    owner: User, plan_id: UUID, revision_id: UUID, reason: str, *, approve: bool
) -> None:
    require_permission(owner, "review_price")
    revision = locked_revision(owner, plan_id, revision_id)
    if revision.state != State.DRAFT or not reason.strip() or len(reason) > 500:
        raise ValidationError("Review a draft and provide a reason.")
    if revision.observed_on > timezone.localdate():
        raise ValidationError("The observation date cannot be in the future.")
    revision.reviewed_at = timezone.now()
    revision.decision_reason = reason.strip()
    revision.state = State.REVIEWED if approve else State.REJECTED
    revision.full_clean()
    revision.save(update_fields=["state", "reviewed_at", "decision_reason"])


@transaction.atomic
def publish(owner: User, plan_id: UUID, revision_id: UUID) -> None:
    require_permission(owner, "publish_price")
    revision = locked_revision(owner, plan_id, revision_id)
    if revision.state != State.REVIEWED or not revision.reviewed_at:
        raise ValidationError("Review this revision before publishing.")
    if timezone.now() >= revision.reviewed_at + PRICE_REVIEW_WINDOW:
        raise ValidationError("Review the source again before publishing.")
    previous = current_price(revision.plan)
    if previous != revision.previous:
        raise ValidationError("The published price has changed. Start a new draft.")
    if previous:
        previous.state = State.SUPERSEDED
        previous.save(update_fields=["state"])
    revision.state = State.PUBLISHED
    revision.published_at = timezone.now()
    revision.save(update_fields=["state", "published_at"])
