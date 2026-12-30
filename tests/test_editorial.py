from datetime import timedelta
from decimal import Decimal
from unittest.mock import patch

from django.contrib.auth.models import User
from django.core.management import call_command
from django.test import Client, TestCase
from django.urls import reverse
from django.utils import timezone

from catalogue.models import Organization, Plan, PriceRevision, Product, Source


class EditorialTests(TestCase):
    def setUp(self) -> None:
        # Synthetic values exercise the workflow in the isolated test database.
        password = "Synthetic-Password-Only-123"
        with patch(
            "catalogue.management.commands.provision_owner.getpass",
            return_value=password,
        ):
            call_command("provision_owner", "owner")
        self.owner = User.objects.get(username="owner")
        provider = Organization.objects.create(
            name="Synthetic provider", official_url="https://example.org"
        )
        product = Product.objects.create(
            provider=provider,
            name="Synthetic tool",
            slug="synthetic",
            official_url="https://example.org/tool",
        )
        self.plan = Plan.objects.create(product=product, name="Test plan")
        self.edit = reverse("edit-price", args=[self.plan.id])
        self.public = reverse("price", args=[self.plan.id])
        self.data = {
            "amount": "0.017",
            "currency": "USD",
            "unit": "minute",
            "source_url": "https://example.org/price",
            "reason": "Initial check",
            "observed_on": timezone.localdate().isoformat(),
        }
        self.client = Client(enforce_csrf_checks=True)
        self.client.get(reverse("editor-login"))
        self.post(reverse("editor-login"), {"username": "owner", "password": password})

    def post(self, path: str, data: dict[str, str], status: int = 302) -> None:
        response = self.client.post(
            path, data, headers={"X-CSRFToken": self.client.cookies["csrftoken"].value}
        )
        self.assertEqual(response.status_code, status)

    def decide(self, revision: PriceRevision, action: str, status: int = 302) -> None:
        path = reverse("decide", args=[self.plan.id, revision.id])
        self.post(path, {"action": action, "reason": "Source checked"}, status)

    def draft(self, **changes: str) -> PriceRevision:
        self.post(self.edit, {**self.data, **changes})
        return PriceRevision.objects.get(state="draft")

    def test_register_plan_and_reject_duplicate(self) -> None:
        values = {
            "provider_name": "Example",
            "provider_url": "https://example.com",
            "product_name": "Example product",
            "product_url": "https://example.com/product",
            "slug": "example-product",
            "plan_name": "Test",
        }
        self.post(reverse("editor"), values)
        self.post(reverse("editor"), values, 200)
        self.assertEqual(
            Plan.objects.filter(product__slug="example-product").count(), 1
        )
        self.post(reverse("editor"), {**values, "product_name": "Different"}, 200)
        self.assertEqual(Product.objects.filter(slug="example-product").count(), 1)

    def test_price_correction_preserves_history(self) -> None:
        original = self.draft()
        self.assertNotContains(Client().get("/"), "Synthetic tool")
        self.assertEqual(self.client.get(self.public).status_code, 404)
        self.decide(original, "publish", 409)
        self.decide(original, "approve")
        self.assertEqual(self.client.get(self.public).status_code, 404)
        self.decide(original, "publish")
        self.assertContains(Client().get("/"), self.public)
        self.assertContains(self.client.get(self.public), "USD 0.017 per minute")
        correction = self.draft(amount="0.021", reason="New price")
        self.decide(correction, "approve")
        self.assertContains(self.client.get(self.public), "USD 0.017 per minute")
        self.decide(correction, "publish")
        self.assertContains(self.client.get(self.public), "USD 0.021 per minute")
        original.refresh_from_db()
        self.assertEqual(original.state, "superseded")
        self.assertEqual(original.amount, Decimal("0.017"))
        self.assertEqual(correction.previous, original)
        self.assertEqual(original.source.url, self.data["source_url"])
        self.assertContains(self.client.get(self.edit), "Owner review")
        self.assertContains(self.client.get(self.edit), "USD 0.017 per minute")

    def test_edit_requires_new_review_and_rejection_stays_private(self) -> None:
        draft = self.draft()
        self.decide(draft, "approve")
        replacement = self.draft(replaces=str(draft.id), amount="0.02")
        self.decide(draft, "publish", 409)
        self.decide(replacement, "publish", 409)
        self.decide(replacement, "reject")
        self.assertEqual(self.client.get(self.public).status_code, 404)
        self.assertEqual(PriceRevision.objects.filter(state="rejected").count(), 2)

    def test_stale_review_cannot_publish_and_old_price_is_flagged(self) -> None:
        original = self.draft()
        self.decide(original, "approve")
        self.decide(original, "publish")
        draft = self.draft(amount="0.019")
        self.decide(draft, "approve")
        PriceRevision.objects.update(reviewed_at=timezone.now() - timedelta(days=31))
        self.decide(draft, "publish", 409)
        self.assertContains(self.client.get(self.public), "Needs re-verification")
        self.assertContains(self.client.get(self.public), "USD 0.017 per minute")

    def test_design_preview_uses_only_published_revisions(self) -> None:
        preview = reverse("design-preview")
        self.plan.product.slug = "github-copilot"
        self.plan.product.save()
        self.plan.name = "Business"
        self.plan.save()
        original = self.draft(amount="8.123")
        self.assertNotContains(self.client.get(preview), "8.123")
        self.decide(original, "approve")
        self.decide(original, "publish")
        self.draft(amount="7.456")
        response = self.client.get(preview)
        self.assertContains(response, "USD 8.123 per minute")
        self.assertContains(response, self.public)
        self.assertNotContains(response, "7.456")
        self.assertNotContains(response, "USD 19 per granted seat")
        public = Client().get("/")
        self.assertContains(public, "USD 8.123 per minute")
        self.assertContains(public, self.public)
        self.assertNotContains(public, "7.456")
        self.assertContains(public, "Research sample")
        self.assertContains(public, "ChatGPT")
        self.assertNotContains(public, "USD 19 per granted seat")
        self.assertContains(public, "Published plan ↗", count=1)

    def test_permissions_and_csrf(self) -> None:
        self.assertEqual(Client().get(self.edit).status_code, 403)
        self.assertEqual(Client().post(self.edit, self.data).status_code, 403)
        self.assertEqual(self.client.post(self.edit, self.data).status_code, 403)
        self.owner.user_permissions.remove(
            self.owner.user_permissions.get(codename="publish_price")
        )
        revision = self.draft()
        self.decide(revision, "approve")
        self.decide(revision, "publish", 403)
        self.owner.is_active = False
        self.owner.save()
        self.assertEqual(self.client.get(self.edit).status_code, 403)

    def test_bad_evidence_is_rejected(self) -> None:
        for changes in (
            {"amount": "-1"},
            {"source_url": "javascript:alert(1)"},
            {"observed_on": (timezone.localdate() + timedelta(days=1)).isoformat()},
            {"currency": "12"},
            {"unit": ""},
        ):
            self.post(self.edit, {**self.data, **changes}, 200)
        self.assertFalse(PriceRevision.objects.exists())
        self.assertFalse(Source.objects.exists())

    def test_failed_publication_rolls_back(self) -> None:
        original = self.draft()
        self.decide(original, "approve")
        self.decide(original, "publish")
        correction = self.draft(amount="0.02")
        self.decide(correction, "approve")
        save = PriceRevision.save

        def fail_after_superseding(instance: PriceRevision, **kwargs: object) -> None:
            if instance.state == "published":
                raise RuntimeError("test")
            save(instance, update_fields=["state"])

        with patch.object(PriceRevision, "save", fail_after_superseding):
            with self.assertRaises(RuntimeError):
                self.decide(correction, "publish")
        self.assertContains(self.client.get(self.public), "USD 0.017 per minute")
        correction.refresh_from_db()
        self.assertEqual(correction.state, "reviewed")
