import sys
from collections.abc import Mapping

from django.core.exceptions import ImproperlyConfigured
from psycopg import ProgrammingError
from psycopg.conninfo import conninfo_to_dict


def trusted_roots() -> str:
    # The bundled macOS OpenSSL points to a CA file absent on this platform.
    return "/etc/ssl/cert.pem" if sys.platform == "darwin" else "system"


def neon_database(url: str) -> dict[str, object]:
    error = ImproperlyConfigured("A valid Neon PostgreSQL connection is required.")
    if not url.startswith(("postgresql://", "postgres://")):
        raise error
    try:
        parts = conninfo_to_dict(url)
    except ProgrammingError, ValueError:
        raise error from None
    if not all(parts.get(key) for key in ("host", "user", "password", "dbname")):
        raise error
    host = str(parts["host"])
    if not host.endswith(".neon.tech") or "," in host:
        raise error
    return {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": parts["dbname"],
        "HOST": parts["host"],
        "PORT": parts.get("port", "5432"),
        "USER": parts["user"],
        "PASSWORD": parts["password"],
        "CONN_MAX_AGE": 0,
        "OPTIONS": {
            "sslmode": "verify-full",
            "sslrootcert": trusted_roots(),
            "channel_binding": "require",
            "connect_timeout": 10,
            "prepare_threshold": None,
        },
    }


def vercel_hosts(env: Mapping[str, str]) -> list[str]:
    hosts = [env.get("VERCEL_URL", "")]
    if env.get("VERCEL_ENV") == "production":
        hosts.append(env.get("VERCEL_PROJECT_PRODUCTION_URL", ""))
    allowed = [host for host in hosts if host]
    if not allowed or any(
        not host[0].isalnum() or not all(c.isalnum() or c in ".-" for c in host)
        for host in allowed
    ):
        raise ImproperlyConfigured("Expected exact Vercel host names.")
    return allowed
