#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
export PATH="$PWD/.venv/bin:$PATH"
unset VERCEL DATABASE_URL PGUSER PGPASSWORD PGPORT PGSERVICE
export DJANGO_SETTINGS_MODULE=catalogue.settings
export DJANGO_SECRET_KEY="$(.venv/bin/python -c 'import secrets; print(secrets.token_urlsafe(48))')"
export PGDATABASE=catalogue
export PGHOST="$(mktemp -d /tmp/catalogue.XXXXXXXX)"

initdb -D "$PGHOST/db" --auth-local=trust --auth-host=reject >/dev/null
pg_ctl -D "$PGHOST/db" -l "$PGHOST/pg.log" -o "-h '' -k $PGHOST" -w start
trap 'pg_ctl -D "$PGHOST/db" -m fast -w stop' EXIT
createdb catalogue
python manage.py migrate --noinput --verbosity 0
printf 'Preview: http://127.0.0.1:8137/preview/\n'
python manage.py runserver 127.0.0.1:8137
