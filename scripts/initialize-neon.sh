#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
if ! test -t 0 || ! test -t 1; then
  echo "Run this from an interactive terminal." >&2
  exit 1
fi
export VERCEL=1 VERCEL_ENV=production VERCEL_URL=localhost
export DJANGO_SECRET_KEY="$(.venv/bin/python -c 'import secrets; print(secrets.token_urlsafe(48))')"
export DJANGO_SETTINGS_MODULE=catalogue.settings
.venv/bin/python -c '
import getpass
import os
import django
from catalogue.hosting import neon_database
from django.core.exceptions import ImproperlyConfigured
from django.core.management import call_command
from django.db import OperationalError, connection

url = getpass.getpass("Direct Neon connection URL (hidden): ").strip()
try:
    database = neon_database(url)
except ImproperlyConfigured:
    raise SystemExit("Invalid Neon URL. Copy the raw PostgreSQL URL from Neon.") from None
if "-pooler." in str(database["HOST"]):
    raise SystemExit("Turn off Connection pooling in Neon and copy the direct URL.")
os.environ["DATABASE_URL"] = url
django.setup()
from catalogue.models import PriceRevision
print("Target:", database["HOST"], "Database:", database["NAME"])
try:
    tables = connection.introspection.table_names()
except OperationalError as error:
    if "certificate verify failed" in str(error).lower():
        raise SystemExit("Neon TLS verification failed. Check the trusted CA bundle.") from None
    raise SystemExit("Neon connection failed. Check the direct URL and network.") from None
if tables:
    raise SystemExit("The database already has tables. Stop and check the target.")
call_command("migrate", plan=True, interactive=False)
if input("Confirm the target is the empty AI-Cat database. Type migrate to continue: ") != "migrate":
    raise SystemExit("Cancelled before applying migrations.")
call_command("migrate", interactive=False)
call_command("migrate", check_unapplied=True, interactive=False)
print("Migration verified. Price revisions:", PriceRevision.objects.count())
'
