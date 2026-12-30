import os
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any
from unittest.mock import patch

from django.template.loader import render_to_string
from django.test import SimpleTestCase

from catalogue.preview import preview_context, public_context, validate_example


class PreviewTests(SimpleTestCase):
    @patch.dict(os.environ, LOGO_DEV_PUBLISHABLE_KEY="")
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
            self.assertNotIn("img.logo.dev", html)

    @patch.dict(os.environ, LOGO_DEV_PUBLISHABLE_KEY="pk_synthetic_test")
    def test_trial_is_limited_to_reviewed_domains(self) -> None:
        for context in (preview_context(), preview_context([])):
            rows = context["examples"]
            remote = {
                row["name"]: row["remote_logo"]
                for row in rows
                if row.get("remote_logo")
            }
            self.assertEqual(len(remote), 17)
            self.assertEqual(
                remote["Jan"],
                "https://img.logo.dev/jan.ai?token=pk_synthetic_test&size=128&fallback=404",
            )
            self.assertTrue(
                remote.keys().isdisjoint(
                    {"LangGraph", "Weglot", "AI Engine", "TRELLIS.2"}
                )
            )
            self.assertEqual(sum(bool(row.get("logo")) for row in rows), 9)
            html = render_to_string("preview.html", context)
            self.assertEqual(html.count('data-logo="https://img.logo.dev/'), 34)
            for url in remote.values():
                self.assertEqual(html.count(url.replace("&", "&amp;")), 2)

    @patch.dict(os.environ, LOGO_DEV_PUBLISHABLE_KEY="pk_synthetic_test")
    def test_hosted_preview_ignores_trial_key(self) -> None:
        with self.settings(HOSTED=True):
            self.assertNotIn(
                "img.logo.dev", render_to_string("preview.html", preview_context())
            )

    @patch.dict(os.environ, LOGO_DEV_PUBLISHABLE_KEY="pk_synthetic_test")
    def test_hosted_logo_setting_is_production_only(self) -> None:
        with self.settings(HOSTED=True):
            with patch.dict(os.environ, VERCEL_ENV="preview"):
                self.assertFalse(public_context([])["logos_enabled"])
            with patch.dict(os.environ, VERCEL_ENV="production"):
                html = render_to_string("preview.html", public_context([]))
                self.assertEqual(html.count('data-logo="https://img.logo.dev/'), 34)
                self.assertIn("Your browser shares its IP address", html)
                with patch.dict(
                    os.environ, LOGO_DEV_PUBLISHABLE_KEY="sk_synthetic_test"
                ):
                    html = render_to_string("preview.html", public_context([]))
                    self.assertNotIn("sk_synthetic_test", html)
                    self.assertNotIn("img.logo.dev", html)

    def test_trial_rejects_secret_or_malformed_keys(self) -> None:
        for key in ("sk_synthetic_test", "pk_bad&extra=1"):
            with patch.dict(os.environ, LOGO_DEV_PUBLISHABLE_KEY=key):
                with self.assertRaisesRegex(ValueError, "publishable key"):
                    preview_context()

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
