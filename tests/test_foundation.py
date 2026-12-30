import os
from unittest.mock import patch

from django.db import OperationalError, connection
from django.test import TestCase
from django.urls import reverse


class HomeTests(TestCase):
    def test_public_home(self) -> None:
        response = self.client.get(reverse("home"))
        self.assertContains(response, "<h1>Find your next AI tool</h1>", html=True)
        self.assertContains(response, "<article ", count=28)
        self.assertContains(response, "Research sample")
        self.assertNotContains(response, "Published plan ↗")
        self.assertNotContains(response, "GPT-Live-Transcribe")
        self.assertNotContains(response, "USD 19 per granted seat")
        self.assertEqual(response.headers["X-Frame-Options"], "DENY")

    def test_database_failure_is_distinct_from_empty_catalogue(self) -> None:
        failure = OperationalError("certificate verify failed: private-example")
        with (
            patch("catalogue.views.PriceRevision.objects.filter", side_effect=failure),
            self.assertLogs("catalogue.hosting", level="ERROR") as logs,
        ):
            response = self.client.get("/")
        self.assertIn(
            "ERROR:catalogue.hosting:catalogue_read_failed reason=tls", logs.output
        )
        self.assertNotIn("private-example", str(logs.output))
        self.assertNotContains(response, "private-example", status_code=503)
        self.assertContains(response, "Try again", status_code=503)
        self.assertNotContains(response, "No plans", status_code=503)

    def test_unknown_route(self) -> None:
        self.assertEqual(self.client.get("/missing/").status_code, 404)


class DatabaseTests(TestCase):
    def test_postgresql_connection(self) -> None:
        self.assertEqual(connection.vendor, "postgresql")
        with connection.cursor() as cursor:
            cursor.execute("SELECT current_database()")
            database = os.environ.get("PGDATABASE", "catalogue")
            self.assertEqual(cursor.fetchone(), (f"test_{database}",))
