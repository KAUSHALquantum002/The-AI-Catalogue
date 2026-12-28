# ADR-0004 — Hosting and budget

Proposed · 2026-12-28 · Project owner approval pending

## Decision requested

Start locally with zero authorized external spend. Evaluate one managed application service and managed PostgreSQL in the same region for staging and production. Keep environments and credentials separate. Self-hosting would shift patching, monitoring and recovery to the team.

## Open inputs and validation

The owner needs to specify a monthly ceiling, currency and region constraints. Compare provider quotes for compute, database, backups, storage, traffic, logs and staging against that ceiling. Obtain approval before provisioning. Confirm retention, restore time and acceptable data loss with the owner. Test backup restoration and rollback to the previous build with compatible migrations in staging. Revisit if cost or recovery targets fail.
