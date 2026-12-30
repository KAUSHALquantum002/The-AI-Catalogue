import os
import ssl
import subprocess
import sys
from pathlib import Path
from unittest.mock import patch

from django.core.exceptions import ImproperlyConfigured
from django.test import SimpleTestCase

from catalogue.hosting import neon_database, trusted_roots, vercel_hosts


class HostingTests(SimpleTestCase):
    def test_hosted_wsgi_excludes_editor(self) -> None:
        env = {
            **os.environ,
            "VERCEL": "1",
            "VERCEL_ENV": "production",
            "VERCEL_URL": "test.vercel.app",
            "DATABASE_URL": "postgres://test:fake@sample-pooler.neon.tech/db",
            "DJANGO_SECRET_KEY": "synthetic-only-" * 5,
        }
        subprocess.run(
            [
                sys.executable,
                "-c",
                """
from importlib import import_module
from pathlib import Path
import tomllib

manifest = tomllib.loads(Path("pyproject.toml").read_text())
module, name = manifest["tool"]["vercel"]["entrypoint"].split(":")
assert callable(getattr(import_module(module), name))
from django.conf import settings
from django.test import Client
assert settings.SESSION_COOKIE_SECURE and settings.CSRF_COOKIE_SECURE
client = Client(HTTP_HOST="test.vercel.app", HTTP_X_FORWARDED_PROTO="https")
assert client.get("/editor/login/").status_code == 404
assert client.get("/editor/").status_code == 404
assert client.get("/preview/").status_code == 404
assert client.get("/", HTTP_HOST="other.vercel.app").status_code == 400
assert client.get("/", HTTP_X_FORWARDED_PROTO="http").status_code == 301
""",
            ],
            env=env,
            check=True,
        )

    def test_neon_settings(self) -> None:
        url = "postgresql://test:fake%40key@sample-pooler.neon.tech/db?sslmode=require"
        with (
            patch("catalogue.hosting.sys.platform", "linux"),
            patch.object(Path, "is_file", return_value=True),
        ):
            config = neon_database(url)
        self.assertEqual(config["PASSWORD"], "fake@key")
        self.assertEqual(config["CONN_MAX_AGE"], 0)
        self.assertEqual(
            config["OPTIONS"],
            {
                "sslmode": "verify-full",
                "sslrootcert": "/etc/pki/tls/certs/ca-bundle.crt",
                "channel_binding": "require",
                "connect_timeout": 10,
                "prepare_threshold": None,
            },
        )

    def test_linux_alternate_trust_stores(self) -> None:
        bundle = "/etc/ssl/certs/ca-certificates.crt"
        with (
            patch("catalogue.hosting.sys.platform", "linux"),
            patch.object(Path, "is_file", side_effect=[False, True]),
        ):
            self.assertEqual(trusted_roots(), bundle)
        with (
            patch("catalogue.hosting.sys.platform", "linux"),
            patch.object(Path, "is_file", return_value=False),
            patch.object(ssl, "get_default_verify_paths") as defaults,
        ):
            defaults.return_value.cafile = "/runtime/ca.pem"
            self.assertEqual(trusted_roots(), "/runtime/ca.pem")
            defaults.return_value.cafile = None
            self.assertEqual(trusted_roots(), "system")

    def test_macos_uses_trusted_bundle_and_verifies_hostname(self) -> None:
        with patch("catalogue.hosting.sys.platform", "darwin"):
            config = neon_database("postgres://test:fake@sample.neon.tech/db")
        options = config["OPTIONS"]
        assert isinstance(options, dict)
        self.assertEqual(options["sslrootcert"], "/etc/ssl/cert.pem")
        self.assertEqual(options["sslmode"], "verify-full")
        self.assertEqual(options["channel_binding"], "require")

    def test_invalid_connection_fails_closed(self) -> None:
        for url in (
            "",
            "postgres://user:pass@localhost/db",
            "postgres://x.neon.tech/db",
        ):
            with self.assertRaises(ImproperlyConfigured):
                neon_database(url)

    def test_hosts_restricted_to_exact_deployment(self) -> None:
        env = {
            "VERCEL_URL": "preview.vercel.app",
            "VERCEL_PROJECT_PRODUCTION_URL": "site.vercel.app",
        }
        self.assertEqual(vercel_hosts(env), ["preview.vercel.app"])
        self.assertEqual(
            vercel_hosts({**env, "VERCEL_ENV": "production"}),
            ["preview.vercel.app", "site.vercel.app"],
        )
        with self.assertRaises(ImproperlyConfigured):
            vercel_hosts({"VERCEL_URL": "*"})
