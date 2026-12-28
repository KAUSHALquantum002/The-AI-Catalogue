# TASK-0002 — Minimal application

Phase 0 · done · Codex · 2026-12-28

## Scope and checks

The owner approved [Django and Python](../decisions/0001-application.md) and [PostgreSQL](../decisions/0002-storage-search.md). The workspace contains documentation and a link check. Python 3.14.4 and Homebrew are available. PostgreSQL tools are absent from PATH.

Build a single server-rendered page and verify PostgreSQL connectivity using a disposable test database. Lock dependencies, document local setup and run formatting, lint, type, test and build checks in a fresh directory. Inspect the page and configure CI. Catalogue data, migrations and editorial features belong to later work.

## Implementation and review

Installed PostgreSQL 17.11 with Homebrew and pinned the Python 3.14.4 environment in requirements.lock. Reviewed package metadata and licenses, including Django under BSD, psycopg under LGPL and the development tools. The lock pins versions for macOS and Linux. Linux installation remains unverified.

Added a Django TemplateView at /, environment-based settings, three tests, a shared check script and a GitHub Actions job. The local cluster uses a private directory and disables TCP. Django uses a separate test database. The secret is generated per session and debug mode is off. Reviewed the settings, templates and workflow. The page uses native browser defaults pending design approval.

## Verification

| Check | Result |
|---|---|
| [README setup](../../README.md) | Fresh source copy with a new virtual environment and private PostgreSQL cluster. The initial sandbox blocked downloads, shared memory and socket access. Authorized retries succeeded. |
| sh scripts/check.sh | Passed in the fresh copy. Markdown, pip check, Ruff format and lint, strict mypy, Django check, three tests and compileall passed. |
| Database test | PostgreSQL created and removed test_catalogue. A duplicate cluster start failed during a rerun. Verified the running instance and reused it. Both temporary servers stopped. |
| Local server and curl | GET / returned 200 after a startup retry. The unknown route test returned 404. Chrome also requested a favicon and received 404. |
| Ruby YAML parse | Fixed the install step containing a colon by using a block scalar. The verify job parsed successfully. |
| Chrome headless | Shortened clipped text twice. Final [320px](../design/TASK-0002-home-320-initial.png) and [1440px](../design/TASK-0002-home-1440-initial.png) captures show the full heading and paragraph. No interactive controls. |

## Handoff

Cloned 3ddae50 with git clone --local --no-hardlinks and repeated the README setup. All checks and three tests passed. GET / returned 200, git status showed a clean checkout and both services stopped. Git flagged existing Markdown hard breaks in the research report. The whitespace check passed for all other files.

Hosted CI remains pending. Continue with the field dictionary and taxonomy for schema review. See [project status](../PROJECT_STATUS.md).
