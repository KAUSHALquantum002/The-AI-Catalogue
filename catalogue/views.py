from typing import TYPE_CHECKING
from uuid import UUID

from django import forms
from django.contrib.auth.decorators import permission_required
from django.contrib.auth.models import User
from django.core.exceptions import PermissionDenied, ValidationError
from django.core.validators import URLValidator
from django.db import DatabaseError
from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_GET, require_http_methods, require_POST

from . import editorial
from .hosting import log_catalogue_failure
from .models import Organization, Plan, PriceRevision, Product

if TYPE_CHECKING:
    PriceFormBase = forms.ModelForm[PriceRevision]
else:
    PriceFormBase = forms.ModelForm


class PriceForm(PriceFormBase):
    source_url = forms.URLField(
        max_length=500, validators=[URLValidator(schemes=["https"])]
    )
    replaces = forms.UUIDField(required=False, widget=forms.HiddenInput)

    class Meta:
        model = PriceRevision
        fields = [
            "amount",
            "currency",
            "unit",
            "interval",
            "region",
            "source_url",
            "observed_on",
            "reason",
            "replaces",
        ]
        widgets = {"observed_on": forms.DateInput(attrs={"type": "date"})}

    def clean_currency(self) -> str:
        code = str(self.cleaned_data["currency"]).upper()
        if len(code) != 3 or not code.isascii() or not code.isalpha():
            raise forms.ValidationError("Use a three-letter currency code.")
        return code

    def clean_observed_on(self) -> object:
        observed = self.cleaned_data["observed_on"]
        if observed > timezone.localdate():
            raise forms.ValidationError("Choose today or an earlier date.")
        return observed


class PlanForm(forms.Form):
    provider_name = forms.CharField(max_length=160)
    provider_url = forms.URLField(
        max_length=500, validators=[URLValidator(schemes=["https"])]
    )
    product_name = forms.CharField(max_length=160)
    product_url = forms.URLField(
        max_length=500, validators=[URLValidator(schemes=["https"])]
    )
    slug = forms.SlugField(max_length=160)
    plan_name = forms.CharField(max_length=160)

    def register(self, owner: User) -> Plan:
        values = self.cleaned_data
        return editorial.register_plan(
            owner,
            Organization(
                name=values["provider_name"], official_url=values["provider_url"]
            ),
            Product(
                name=values["product_name"],
                official_url=values["product_url"],
                slug=values["slug"],
            ),
            Plan(name=values["plan_name"]),
        )


@require_GET
def home(request: HttpRequest) -> HttpResponse:
    try:
        prices = list(
            PriceRevision.objects.filter(state=PriceRevision.State.PUBLISHED)
            .select_related("plan__product")
            .order_by("plan__product__name", "plan__name", "id")[:30]
        )
    except DatabaseError as error:
        log_catalogue_failure(error)
        return render(request, "home.html", {"unavailable": True}, status=503)
    return render(request, "home.html", {"prices": prices})


@require_GET
def public_price(request: HttpRequest, plan_id: UUID) -> HttpResponse:
    price = get_object_or_404(
        PriceRevision.objects.select_related("plan__product", "source"),
        plan_id=plan_id,
        state=PriceRevision.State.PUBLISHED,
    )
    stale = (
        price.reviewed_at is None
        or timezone.now() >= price.reviewed_at + editorial.PRICE_REVIEW_WINDOW
    )
    return render(request, "price.html", {"price": price, "stale": stale})


@never_cache
@require_http_methods(["GET", "POST"])
@permission_required("catalogue.view_plan", raise_exception=True)
def editor(request: HttpRequest) -> HttpResponse:
    form = PlanForm(request.POST if request.method == "POST" else None)
    if request.method == "POST" and form.is_valid():
        if not isinstance(request.user, User):
            raise PermissionDenied
        try:
            plan = form.register(request.user)
        except ValidationError as error:
            form.add_error(None, ValidationError(error.messages))
        else:
            return redirect("edit-price", plan_id=plan.id)
    plans = Plan.objects.select_related("product").order_by("product__name", "name")
    return render(request, "editor.html", {"plans": plans, "form": form})


@never_cache
@require_http_methods(["GET", "POST"])
@permission_required("catalogue.view_pricerevision", raise_exception=True)
def edit_price(request: HttpRequest, plan_id: UUID) -> HttpResponse:
    plan = get_object_or_404(Plan, pk=plan_id)
    current = editorial.current_price(plan)
    pending = editorial.pending_price(plan)
    form = PriceForm(
        request.POST if request.method == "POST" else None,
        initial={"replaces": pending.id if pending else None},
    )
    if request.method == "POST" and form.is_valid():
        if not isinstance(request.user, User):
            raise PermissionDenied
        try:
            editorial.save_draft(
                request.user,
                plan_id,
                form.save(commit=False),
                form.cleaned_data["source_url"],
                form.cleaned_data["replaces"],
            )
        except ValidationError as error:
            form.add_error(None, error)
        else:
            return redirect("edit-price", plan_id=plan_id)
    history = (
        PriceRevision.objects.filter(plan=plan)
        .select_related("source", "author")
        .order_by("-created_at")
    )
    return render(
        request,
        "edit-price.html",
        {
            "plan": plan,
            "pending": pending,
            "current": current,
            "history": history,
            "form": form,
        },
    )


@never_cache
@require_POST
@permission_required("catalogue.view_pricerevision", raise_exception=True)
def decide(request: HttpRequest, plan_id: UUID, revision_id: UUID) -> HttpResponse:
    if not isinstance(request.user, User):
        raise PermissionDenied
    action = request.POST.get("action")
    try:
        if action == "publish":
            editorial.publish(request.user, plan_id, revision_id)
        elif action in {"approve", "reject"}:
            if len(request.POST.get("reason", "")) > 500:
                return HttpResponse("Review reason is too long.", status=400)
            editorial.review(
                request.user,
                plan_id,
                revision_id,
                request.POST.get("reason", ""),
                approve=action == "approve",
            )
        else:
            return HttpResponse("Choose a review action.", status=400)
    except ValidationError as error:
        return HttpResponse(
            " ".join(error.messages), content_type="text/plain", status=409
        )
    return redirect("edit-price", plan_id=plan_id)
