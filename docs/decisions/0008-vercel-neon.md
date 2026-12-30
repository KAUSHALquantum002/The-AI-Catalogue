# ADR-0008 — Vercel and Neon first

Accepted · 2026-12-30 · Owner selected Vercel and Neon before catalogue population. Supersedes the hosting sequence in [ADR-0004](0004-hosting-budget.md). The zero-spend limit remains binding.

Use the existing Django application on Vercel Hobby with Neon Free PostgreSQL. The first deployment is a public, read-only Phase 1 site with an empty database. The owner will add records after checking the live site. GitHub remains the source repository and CI host. Retire automatic Pages publishing. The earlier static preview lacks live database reads and would duplicate the public site.

Use a pooled connection for requests and a direct connection for explicit migrations. Keep local, test and hosted databases separate. Disable the editor on Vercel until access, recovery and retention are reviewed under [ADR-0003](0003-editor-access.md). The initial site needs no public account.

The [deployment runbook](../runbooks/vercel-neon.md) covers verification and rollback. Revisit the plan if free quotas or eligibility change. [Vercel Hobby](https://vercel.com/docs/plans/hobby) · [Neon plans](https://neon.com/docs/introduction/plans)
