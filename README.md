# The AI Catalogue

The AI Catalogue is a personal project for comparing AI tools using source-backed facts about features, prices and limits. We plan to release the code as open source. The [project plan](docs/decisions/0007-open-source.md) records the non-commercial scope and pending license choice.

Phase 1 adds a local solo editor and a public price page for each published plan. See [project status](docs/PROJECT_STATUS.md) and the [development instructions](AGENTS.md).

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
python manage.py migrate --noinput
sh scripts/check.sh
python manage.py runserver 127.0.0.1:8137 --noreload
```

Visit [the local page](http://127.0.0.1:8137/). Stop Django with Ctrl+C, then stop the database with `pg_ctl -D "$PGHOST/db" -m fast -w stop`. The temporary directory holds the cluster until the operating system clears it.

The check script verifies Markdown links, package consistency, Ruff formatting and lint, strict mypy, Django configuration, tests and Python bytecode compilation. Django creates and removes `test_catalogue` for the database tests. Use the private cluster above for this workflow.

## Try the solo editor

After migrating a fresh local database, run this once in the same environment before starting the server. Enter a password when prompted.

```sh
python manage.py provision_owner owner
```

Sign in at [the local editor](http://127.0.0.1:8137/editor/login/). Create a plan with the official provider and product URLs. Save a draft with its price, unit, source URL, observation date and reason. Confirm the source and date, then publish the reviewed price. The editor links to the public price page and retains prior revisions.

The temporary cluster is for testing. For persistent records, use a dedicated database and follow the [recovery guide](docs/runbooks/history-recovery.md). The editor currently supports a single base rate per plan.

## Hosting

The [Vercel and Neon runbook](docs/runbooks/vercel-neon.md) covers the read-only launch. The homepage combines published plans from PostgreSQL with [owner-approved research](templates/assets/research.json). Changes to the bundled research require review before pushing to main. The editor is available locally.

## Catalogue design preview

For a live review before committing, run this command from the project root after [local setup](#local-setup).

```sh
sh scripts/preview-local.sh
```

Open [the local preview](http://127.0.0.1:8137/preview/). Save changes to the templates, styles, scripts or research data and refresh the browser. Django reloads Python changes automatically. Keep the terminal open and press Ctrl+C to stop Django and the temporary PostgreSQL cluster. Each session starts with an empty local database, so the preview displays the research samples. The production connection is excluded.

With the virtual environment active, build the static homepage into a new directory. The preview uses [dated research examples](templates/assets/research.json) and needs no running database.

```sh
sh scripts/build-preview.sh preview-output
```

Open the generated `index.html` in a browser. The single file includes the images, search, filters and details. It uses two published price snapshots and 28 research samples. Review the [evidence rules](docs/data/preview-fields.md) before editing the examples.

With the local database and Django server running, visit [the connected preview](http://127.0.0.1:8137/preview/). It reads the same published revisions as the homepage and uses the current price for a matching product slug and plan. Unmatched research entries stay labeled as samples. See the [design review](docs/tasks/TASK-0013-catalogue-ui.md).

### Optional local logo trial

With the virtual environment active, paste your Logo.dev **publishable** key beginning with `pk_` at the prompt. This creates a separate preview in a new temporary directory.

```sh
read -r logo_key
trial_dir="$(mktemp -d)"
LOGO_DEV_PUBLISHABLE_KEY="$logo_key" sh scripts/build-preview.sh "$trial_dir/preview"
unset logo_key
open "$trial_dir/preview/index.html"
```

The generated file contains the public key. Opening it requests logos from Logo.dev as the [17 candidate cards](docs/tasks/TASK-0018-logo-review.md) enter view. The provider receives the browser's IP address. Missing images fall back to the product name. For the connected preview, use `LOGO_DEV_PUBLISHABLE_KEY="$logo_key" sh scripts/preview-local.sh` after reading the key. Omit the variable for the offline default. Never use a secret key.

Configuration comes from the shell. [.env.example](.env.example) lists supported variables. Keep secrets out of version control. The development server and socket configuration are for local use.
