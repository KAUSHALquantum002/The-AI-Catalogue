import os
from unittest.mock import patch

from django.db import DatabaseError, connection
from django.test import TestCase
from django.urls import reverse


class HomeTests(TestCase):
    def test_public_home(self) -> None:
        response = self.client.get(reverse("home"))
        self.assertContains(response, "<h1>The AI Catalogue</h1>", html=True)
        self.assertContains(response, "No plans have been published yet.")
        self.assertEqual(response.headers["X-Frame-Options"], "DENY")

    def test_database_failure_is_distinct_from_empty_catalogue(self) -> None:
        with patch(
            "catalogue.views.PriceRevision.objects.filter", side_effect=DatabaseError
        ):
            response = self.client.get("/")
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
