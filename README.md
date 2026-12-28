# The AI Catalogue

The AI Catalogue is a personal project for comparing AI tools using source-backed facts about features, prices and limits. We plan to release the code as open source. The [project plan](docs/decisions/0007-open-source.md) records the non-commercial scope and pending license choice.

Phase 0 provides a public Django page at `/` and a PostgreSQL integration test. See [project status](docs/PROJECT_STATUS.md) and the [development instructions](AGENTS.md).

## Local setup

Use Python 3.14 and PostgreSQL 17 tools. On macOS with Homebrew, install `postgresql@17` using `brew install postgresql@17` and add its binaries to your shell.

```sh
export PATH="$(brew --prefix postgresql@17)/bin:$PATH"
```

From the project root, create a virtual environment and install the pinned packages.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install --only-binary=:all: -r requirements.lock
```

## Run locally

Use a fresh private directory and a socket-only PostgreSQL instance for this session. The directory restricts access to your account. Keep these exports in the same shell and use a dedicated local database for tests.

```sh
export PGHOST="$(mktemp -d /tmp/catalogue.XXXXXXXX)"
export PGDATABASE=catalogue
export DJANGO_SECRET_KEY="$(python -c 'import secrets; print(secrets.token_urlsafe(48))')"
initdb -D "$PGHOST/db" --auth-local=trust --auth-host=reject
pg_ctl -D "$PGHOST/db" -l "$PGHOST/pg.log" -o "-h '' -k $PGHOST" -w start
createdb catalogue
sh scripts/check.sh
python manage.py runserver 127.0.0.1:8137 --noreload
```

Visit [the local page](http://127.0.0.1:8137/). Stop Django with Ctrl+C, then stop the database with `pg_ctl -D "$PGHOST/db" -m fast -w stop`. The temporary directory holds the cluster until the operating system clears it.

The check script verifies Markdown links, package consistency, Ruff formatting and lint, strict mypy, Django configuration, five tests and Python bytecode compilation. Django creates and removes `test_catalogue` for the database test. Use the private cluster above for this workflow.

## GitHub Pages preview

With the virtual environment active, build the static homepage into a new directory. The preview uses [dated research examples](docs/data/preview.json) and needs no running database.

```sh
sh scripts/build-preview.sh preview-output
```

The output contains only `index.html`. Review the [evidence rules](docs/data/preview-fields.md) before editing the examples. A push to main that changes the preview data, template, renderer or workflow triggers the Pages deployment.

Configuration comes from the shell. [.env.example](.env.example) lists supported variables. Keep secrets out of version control. The development server and socket configuration are for local use.
