import json
import re
from datetime import date
from typing import Any
from urllib.parse import urlsplit

from django.conf import settings

SOURCES = {
    "docs.github.com",
    "marketplace.visualstudio.com",
    "developers.openai.com",
}


def validate_example(example: dict[str, Any]) -> None:
    for field in ("name", "kind", "detail", "checked", "source", "detail_source"):
        value = example.get(field)
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"Missing {field}")
    if example["kind"] not in {"plan", "extension", "model"}:
        raise ValueError("Unknown example type")
    if date.fromisoformat(example["checked"]) > date.today():
        raise ValueError("Future source check")
    for field in ("source", "detail_source"):
        url = urlsplit(example[field])
        if url.scheme != "https" or url.netloc not in SOURCES or not url.path:
            raise ValueError(f"Invalid {field}")

    price = example["price"]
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


def preview_context() -> dict[str, Any]:
    path = settings.BASE_DIR / "docs/data/preview.json"
    examples = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(examples, list) or not examples:
        raise ValueError("Expected a non-empty list of source examples")
    for example in examples:
        validate_example(example)
    return {"examples": examples}
