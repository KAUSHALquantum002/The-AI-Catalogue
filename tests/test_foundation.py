import os

from django.db import connection
from django.test import SimpleTestCase, TestCase
from django.urls import reverse


class HomeTests(SimpleTestCase):
    def test_public_home(self) -> None:
        response = self.client.get(reverse("home"))
        self.assertContains(response, "<h1>The AI Catalogue</h1>", html=True)
        self.assertEqual(response.headers["X-Frame-Options"], "DENY")

    def test_unknown_route(self) -> None:
        self.assertEqual(self.client.get("/missing/").status_code, 404)


class DatabaseTests(TestCase):
    def test_postgresql_connection(self) -> None:
        self.assertEqual(connection.vendor, "postgresql")
        with connection.cursor() as cursor:
            cursor.execute("SELECT current_database()")
            database = os.environ.get("PGDATABASE", "catalogue")
            self.assertEqual(cursor.fetchone(), (f"test_{database}",))
