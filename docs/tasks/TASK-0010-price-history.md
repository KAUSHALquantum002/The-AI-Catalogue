# TASK-0010 — First catalogue price correction

Phase 1 · done · Codex · 2026-12-29

## Scope

Start with the [catalogue contract](../decisions/0005-catalogue-contract.md) and [solo workflow](../decisions/0003-editor-access.md). A single plan price must support evidence, private drafts, review, publication and correction with history. Use a disposable PostgreSQL cluster and synthetic inputs for verification. The static preview has no catalogue database.

Verify migration, permission checks, a rejected direct publication, a corrected price and recovery of the prior value. Keep the first implementation limited to one base price per plan. Additional price components, taxonomy, catalogue import and public browsing follow separately.

## Implementation

Added the initial Django migration, owner provisioning, session authentication and permission checks. The editor creates a provider, product and plan, then records one base rate per plan. Each revision links the source, observation date, author, reason, decision and previous published price. The solo owner is the reviewer. A replacement creates a new draft and invalidates the previous review. Publication locks the plan and replaces the visible price in one transaction.

The editor and public detail page use the preview's native styling, a single column, labeled inputs, 44px controls and visible focus outlines. The public page shows only published data and flags reviews older than 30 days. Timestamps use Asia/Kolkata for display and UTC for storage.

## Verification

- Applied migrations in a fresh private PostgreSQL cluster. `makemigrations --check --dry-run` showed no changes. Reversed and reapplied the catalogue migration on the empty rehearsal database only.
- `sh scripts/check.sh` passed documentation checks, package consistency, Ruff, strict mypy, Django checks, 12 tests and bytecode compilation. Tests covered owner login, permission revocation, CSRF, duplicate plans, bad evidence, private drafts, stale prices, corrections and transactional rollback.
- Fixed a preview test interpreter mismatch, a runtime form typing error, missing optional draft fields and decimal display padding. A stale-review test initially expired the login session by advancing the global clock. Backdating only the review timestamps fixed the test.
- Chrome checked the empty editor, draft and published pages at 320, 390, 768, 1024 and 1440px without horizontal overflow. First Tab focus was visible on each page. Synthetic captures show the draft at [320px](../design/TASK-0010-draft-320.png) and [1440px](../design/TASK-0010-draft-1440.png), and the public price at [320px](../design/TASK-0010-published-320.png) and [1440px](../design/TASK-0010-published-1440.png). Full keyboard traversal, zoom and contrast remain open.

## Handoff

See [local setup](../../README.md). This slice assumes one unit per base rate and does not cover multi-component billing, unknown price entry, archiving, regional comparisons or automatic imports. No real catalogue records were added. Hosted CI and deployment are pending. The working tree contains staged and unstaged changes. Review both before committing.
