import os
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any

from django.template.loader import render_to_string
from django.test import SimpleTestCase

from catalogue.preview import preview_context, validate_example


class PreviewTests(SimpleTestCase):
    def test_local_preview_matches_template(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "preview"
            env = {
                **os.environ,
                "PATH": f"{Path(sys.executable).parent}:{os.environ['PATH']}",
            }
            subprocess.run(
                ["sh", "scripts/build-preview.sh", str(target)], check=True, env=env
            )
            page = target / "index.html"
            self.assertEqual(list(target.iterdir()), [page])
            html = render_to_string("preview.html", preview_context())
            self.assertEqual(page.read_text(encoding="utf-8"), html)
            self.assertIn("Separate extension price not verified", html)
            self.assertIn("USD 0.017 per minute of live audio", html)
            self.assertEqual(html.count("<article "), 30)
            self.assertEqual(html.count('data-kind="Plugin"'), 5)
            self.assertEqual(
                html.count('<article data-kind="Tool" data-category="Chatbot"'), 3
            )
            self.assertEqual(
                html.count('<article data-kind="Tool" data-category="Creative"'), 8
            )
            self.assertEqual(
                html.count('<article data-kind="Plugin" data-category="Plugin"'), 5
            )
            self.assertIn("EUR 20 per month, billed annually", html)
            self.assertIn("Free tier", html)
            self.assertIn("Free outputs are public", html)
            self.assertIn("at least 24 GB", html)
            self.assertEqual(html.count("Published plan ↗"), 2)

    def test_incomplete_or_unsafe_evidence_is_rejected(self) -> None:
        # Synthetic validation input, never included in the public preview.
        example: dict[str, Any] = {
            "name": "Test",
            "kind": "plan",
            "checked": "2020-01-01",
            "source": "https://docs.github.com/test",
            "detail_source": "https://docs.github.com/test",
            "detail": "Test",
            "price": {"amount": "1", "currency": "USD", "unit": "seat"},
        }
        validate_example(example)
        for changes in (
            {"source": ""},
            {"detail_source": "javascript:alert(1)"},
            {"checked": "invalid"},
            {"category": "Chatbot"},
            {"price": {"amount": "1", "currency": "USD"}},
            {"price": {"amount": "-1", "currency": "USD", "unit": "seat"}},
        ):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                validate_example({**example, **changes})
