import subprocess
import tempfile
from pathlib import Path
from typing import Any

from django.test import SimpleTestCase

from catalogue.preview import validate_example


class PreviewTests(SimpleTestCase):
    def test_static_build_matches_home(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "preview"
            subprocess.run(["sh", "scripts/build-preview.sh", str(target)], check=True)
            page = target / "index.html"
            self.assertEqual(list(target.iterdir()), [page])
            response = self.client.get("/")
            self.assertEqual(page.read_bytes(), response.content)
            self.assertContains(response, "Separate extension price not verified")
            self.assertContains(response, "USD 0.017 per minute of live audio")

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
            {"price": {"amount": "1", "currency": "USD"}},
            {"price": {"amount": "-1", "currency": "USD", "unit": "seat"}},
        ):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                validate_example({**example, **changes})
