# ADR-0002 — Storage and search

Accepted for PostgreSQL · 2026-12-28 · Project owner approved PostgreSQL for Phase 0 in this session. Search design remains proposed.

## Storage decision and search proposal

Use PostgreSQL across development, test and deployment. Start with indexed relational filters and PostgreSQL text search over published names, aliases and controlled terms. Keep eligibility in deterministic domain rules. Sort ties by stable ID. [Database support](https://docs.djangoproject.com/en/5.2/ref/databases/)

## Rationale and trade-offs

Transactional publication ties a revision to its evidence. Foreign keys preserve relationships and exact decimals preserve price precision. SQLite simplifies local setup but changes the search and concurrency environment. A separate index introduces synchronization and recovery work. PostgreSQL requires local provisioning and a backup plan.

## Validation and rollback

Approve the [logical schema](0005-catalogue-contract.md) before migrations. Test concurrent publication, conflicting claims, missing values and stable pagination. Measure representative queries before adding search infrastructure. Rehearse restore and compatible migration rollback on disposable data. Revisit if measured relevance or latency misses agreed targets.
