# TASK-0008 — History and recovery

Phase 0 · done · Codex · 2026-12-28

The owner approved [ADR-0005](../decisions/0005-catalogue-contract.md) and plans to move the Django application to Vercel later. Record that direction in [ADR-0004](../decisions/0004-hosting-budget.md). Verify that a local PostgreSQL backup restores synthetic history, source references and exact amounts into a separate database. The project currently has a static preview and an empty application schema.

## Verification

Reviewed the Vercel Django and PostgreSQL integration guides and the PostgreSQL 17 backup documentation. The first local cluster initialization hit a shared-memory restriction. The authorized retry succeeded. PostgreSQL 17.11 exported a custom archive with pg_dump and restored it with pg_restore in one transaction. The source and restored query outputs matched byte for byte. Three revisions preserved two decimal values and one null. The restored foreign key count was one. The temporary cluster stopped successfully.

The [recovery runbook](../runbooks/history-recovery.md) records the rehearsal and the later hosted checks. The fixture was independent of application models. No live records or external services were involved. Documentation links and whitespace checks passed.

## Handoff

The owner confirmed solo staffing in [TASK-0009](TASK-0009-solo-review.md). Review the remaining Phase 0 gates and agree on hosted retention and recovery targets before provisioning.
