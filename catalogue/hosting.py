import logging
import sys
from collections.abc import Mapping

from django.core.exceptions import ImproperlyConfigured
from django.db import DatabaseError
from psycopg import ProgrammingError
from psycopg.conninfo import conninfo_to_dict


def log_catalogue_failure(error: DatabaseError) -> None:
    # Connection failures can lack a SQLSTATE. Only log fixed labels, never
    # the driver message, which may contain connection details.
    cause = error.__cause__ or error
    state = getattr(cause, "sqlstate", None)
    message = str(cause).lower()
    if state in ("42P01", "42703"):
        reason = "schema"
    elif state == "42501":
        reason = "permissions"
    elif state == "3D000":
        reason = "database_name"
    elif state in ("28P01", "28000") or "password authentication failed" in message:
        reason = "authentication"
    elif "channel binding" in message:
        reason = "channel_binding"
    elif "certificate" in message or "ssl error" in message:
        reason = "tls"
    elif "timeout" in message or "timed out" in message:
        reason = "timeout"
    else:
        reason = "unknown"
    logging.getLogger(__name__).error("catalogue_read_failed reason=%s", reason)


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
