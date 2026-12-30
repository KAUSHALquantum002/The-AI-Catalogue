# PostgreSQL history recovery

Phase 0 · Local rehearsal verified on PostgreSQL 17.11 · 2026-12-28

## Local rehearsal

Use a private, socket-only cluster as described in the [README](../../README.md). Use a fresh cluster with the PostgreSQL binaries on PATH. The operator needs permission to create databases. The fixture contains synthetic records only.

```sh
set -e
umask 077
createdb sample
createdb restored
psql -X -v ON_ERROR_STOP=1 -d sample <<'SQL'
CREATE TABLE sample_source (id uuid PRIMARY KEY, label text NOT NULL);
CREATE TABLE sample_revision (
  id uuid PRIMARY KEY,
  source_id uuid REFERENCES sample_source(id),
  observed_on date NOT NULL,
  amount numeric
);
WITH source AS (
  INSERT INTO sample_source VALUES (gen_random_uuid(), 'Synthetic fixture') RETURNING id
)
INSERT INTO sample_revision
SELECT gen_random_uuid(), source.id, v.observed_on, v.amount
FROM source CROSS JOIN (VALUES
  (make_date(2026,1,1), 0.012::numeric),
  (make_date(2026,2,1), 0.017::numeric),
  (make_date(2026,3,1), NULL::numeric)
) v(observed_on,amount);
SQL
pg_dump -Fc -d sample -f "$PGHOST/sample.dump"
pg_restore --exit-on-error --single-transaction --no-owner --no-privileges \
  -d restored "$PGHOST/sample.dump"
for db in sample restored; do
  psql -X -v ON_ERROR_STOP=1 -At -d "$db" -c \
    "SELECT r.id,s.id,s.label,r.observed_on,r.amount FROM sample_revision r JOIN sample_source s ON s.id=r.source_id ORDER BY r.observed_on" > "$PGHOST/$db.rows"
done
cmp "$PGHOST/sample.rows" "$PGHOST/restored.rows"
psql -X -At -d restored -c "SELECT count(*),count(amount),min(amount),max(amount) FROM sample_revision"
pg_ctl -D "$PGHOST/db" -m fast -w stop
```

Expect identical rows and `3|2|0.012|0.017`. The archive is a local test file. Keep real backups encrypted and outside the repository. Only restore trusted archives. [pg_dump](https://www.postgresql.org/docs/17/app-pgdump.html) · [pg_restore](https://www.postgresql.org/docs/17/app-pgrestore.html)

## Later hosting transition

The project owner approves the destination and recovery targets. The operator rehearses the transfer with the actual schema in a separate staging database. Verify IDs, counts, evidence links, revision order, decimal values, unknown states, access controls and the ability to read history through Django. Recreate target roles and privileges explicitly.

Before switching traffic, pause editorial writes, take a final backup and verify the restored records. Keep the previous database available until the new deployment passes checks. If verification fails, keep the old service active. If writes have resumed on the new database, reconcile those changes before switching back. Hosted recovery and rollback remain untested.
