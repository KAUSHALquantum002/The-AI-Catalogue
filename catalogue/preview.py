import json
import re
from base64 import b64encode
from datetime import date
from typing import Any
from urllib.parse import urlsplit

from django.conf import settings
from django.db import DatabaseError
from django.http import HttpRequest, HttpResponse
from django.shortcuts import render
from django.urls import reverse
from django.utils import timezone
from django.views.decorators.http import require_GET

from . import editorial
from .hosting import log_catalogue_failure
from .models import PriceRevision

SOURCES = {
    "docs.github.com",
    "marketplace.visualstudio.com",
    "developers.openai.com",
    "help.openai.com",
    "support.claude.com",
    "claude.com",
    "docs.midjourney.com",
    "www.notion.com",
    "www.jan.ai",
    "www.synthesia.io",
    "www.opus.pro",
    "www.firecrawl.dev",
    "www.tavily.com",
    "openrouter.ai",
    "n8n.io",
    "docs.langchain.com",
    "docs.crewai.com",
    "wordpress.org",
    "www.meshy.ai",
    "www.tripo3d.ai",
    "www.sloyd.ai",
    "suno.com",
    "elevenlabs.io",
    "www.harvey.ai",
    "spellbook.com",
    "www.abridge.com",
    "www.ambiencehealthcare.com",
}
PRODUCT_SITES = SOURCES | {
    "chatgpt.com",
    "claude.ai",
    "github.com",
    "www.midjourney.com",
    "www.langchain.com",
    "crewai.com",
}
KINDS = {
    "application": "Tool",
    "plan": "Tool",
    "model": "Model",
    "extension": "Plugin",
    "api": "API",
    "framework": "Framework",
}


def validate_example(example: dict[str, Any]) -> None:
    for field in ("name", "kind", "detail", "checked", "source", "detail_source"):
        value = example.get(field)
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"Missing {field}")
    if example["kind"] not in KINDS:
        raise ValueError("Unknown example type")
    if "category" in example and (
        example["kind"] != "application"
        or example["category"] not in ("Chatbot", "Creative")
    ):
        raise ValueError("Invalid application category")
    if date.fromisoformat(example["checked"]) > date.today():
        raise ValueError("Future source check")
    for field in ("source", "detail_source", "official"):
        if field == "official" and field not in example:
            continue
        url = urlsplit(example[field])
        allowed = PRODUCT_SITES if field == "official" else SOURCES
        trusted_repo = url.netloc == "github.com" and url.path == "/microsoft/TRELLIS.2"
        if (
            url.scheme != "https"
            or not url.path
            or not (url.netloc in allowed or trusted_repo)
        ):
            raise ValueError(f"Invalid {field}")

    price = example["price"]
    if example.get("free_tier") and (price is not None or not example.get("plan")):
        raise ValueError("A free tier requires a named plan and no numeric rate")
    if price is None:
        return
    if not isinstance(price, dict) or not all(
        isinstance(price.get(key), str) and price[key].strip()
        for key in ("amount", "currency", "unit")
    ):
        raise ValueError("Price needs an amount, currency and unit")
    if not re.fullmatch(r"[0-9]+(?:\.[0-9]+)?", price["amount"]):
        raise ValueError("Expected a decimal string")
    if not re.fullmatch(r"[A-Z]{3}", price["currency"]):
        raise ValueError("Expected a three-letter currency code")


def asset(name: str, *, research: bool = False) -> str:
    if not re.fullmatch(r"[a-z]+\.(png|jpg)", name):
        raise ValueError("Invalid preview asset")
    folder = "docs/design/assets" if research else "templates/assets"
    path = settings.BASE_DIR / folder / name
    mime = "image/png" if name.endswith(".png") else "image/jpeg"
    return f"data:{mime};base64,{b64encode(path.read_bytes()).decode('ascii')}"


def published_entry(price: PriceRevision) -> dict[str, Any]:
    product = price.plan.product
    unit = price.unit
    if price.interval:
        unit += f" per {price.interval}"
    return {
        "name": product.name,
        "provider": product.provider.name,
        "plan": price.plan.name,
        "official": product.official_url,
        "source": price.source.url,
        "observed": price.observed_on,
        "region": price.region,
        "reviewed": price.reviewed_at,
        "stale": not price.reviewed_at
        or timezone.now() >= price.reviewed_at + editorial.PRICE_REVIEW_WINDOW,
        "published": True,
        "published_url": reverse("price", args=[price.plan.id]),
        "price": {
            "amount": price.display_amount,
            "currency": price.currency,
            "unit": unit,
        },
    }


def public_context(prices: list[PriceRevision]) -> dict[str, Any]:
    # Match both the slug and official URL before displaying a provider mark.
    identities = {
        ("github-copilot", "https://github.com/features/copilot"): (
            "Tool",
            "github.png",
        ),
        (
            "gpt-live-transcribe",
            "https://developers.openai.com/api/docs/models/gpt-live-transcribe",
        ): ("Model", "openai.png"),
    }
    entries = []
    for price in prices:
        entry = published_entry(price)
        product = price.plan.product
        identity = identities.get((product.slug, product.official_url))
        if identity:
            entry["type"], icon = identity
            entry["logo"] = asset(icon)
        else:
            entry["type"] = ""
        entries.append(entry)
    return {"examples": entries, "artwork": asset("stack.jpg"), "public": True}


def preview_context(prices: list[PriceRevision] | None = None) -> dict[str, Any]:
    path = settings.BASE_DIR / "docs/data/preview.json"
    examples = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(examples, list) or not examples:
        raise ValueError("Expected a non-empty list of source examples")
    published = {
        (price.plan.product.slug, price.plan.name): price for price in prices or []
    }
    for example in examples:
        validate_example(example)
        example["observed"] = date.fromisoformat(example["checked"])
        example["type"] = KINDS[example["kind"]]
        if icon := example.get("icon"):
            example["logo"] = asset(
                f"{icon}.png", research=icon not in {"github", "openai"}
            )
        if prices is not None:
            example.pop("published_url", None)
        elif "published_url" in example:
            if not re.fullmatch(
                r"https://aicatneon\.vercel\.app/tools/plans/[0-9a-f-]{36}/",
                example["published_url"],
            ):
                raise ValueError("Invalid published link")
            example["published"] = True
            example["reviewed"] = example["observed"]
        price = published.pop((example.get("slug"), example["plan"]), None)
        if price:
            example.update(published_entry(price))
        elif example.get("price") or example.get("free_tier"):
            example["stale"] = (
                timezone.localdate() - example["observed"]
                >= editorial.PRICE_REVIEW_WINDOW
            )
    for price in published.values():
        examples.append(published_entry(price))
    return {
        "examples": examples,
        "artwork": asset("stack.jpg"),
        "connected": prices is not None,
    }


@require_GET
def design_preview(request: HttpRequest) -> HttpResponse:
    try:
        prices = editorial.published_prices()
    except DatabaseError as error:
        log_catalogue_failure(error)
        return render(request, "home.html", {"unavailable": True}, status=503)
    return render(request, "preview.html", preview_context(prices))
