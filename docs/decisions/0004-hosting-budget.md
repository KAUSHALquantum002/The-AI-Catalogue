# ADR-0004 — Hosting and budget

2026-12-28 · Project owner confirmed zero spend and free services only, with Vercel planned for the later Django deployment. Database provider selection remains open.

## Budget decision

The current spending ceiling is zero across hosting, databases, storage, backups, bandwidth and CI. A future budget is undecided. Choose free plans with usage limits that prevent charges. Avoid trials that convert to paid plans and automatic upgrades. If a service reaches its limit, pause usage and review options with the owner.

## Static preview

The owner enabled GitHub Pages with GitHub Actions for the personal project on 2026-12-28. The [preview workflow](../tasks/TASK-0006-pages-preview.md) packages the existing homepage. The [published preview](https://kaushalquantum002.github.io/The-AI-Catalogue/) returned HTTP 200 after deployment of 4b00996.

## Later Django deployment

Keep GitHub Pages for the static preview. Use local PostgreSQL for development and tests. From the first editorial record in Phase 1, preserve price history, evidence and revisions under [ADR-0005](0005-catalogue-contract.md). When Django moves to Vercel, connect it to a managed PostgreSQL database. [Vercel Django guide](https://vercel.com/docs/frameworks/full-stack/django) · [PostgreSQL integrations](https://vercel.com/docs/postgres)

Vercel Hobby and Neon Free are candidates under the zero-spend constraint. Confirm eligibility and quotas before provisioning. Reassess the host if the project becomes commercial. The [hosting review](../tasks/TASK-0004-free-hosting.md) covers alternatives and plan limits.

## Validation and rollback

Request owner approval for the provider pair and preview before creating resources. Confirm region constraints, usage caps, project visibility and credential access. Use isolated environments. Verify Python 3.14, Django rendering, encrypted PostgreSQL connectivity, connection pooling and idle wake-up times. Keep secrets in server-side environment settings.

Before storing editorial data, agree on retention and recovery targets. Test encrypted exports to approved storage and restoration into a separate database. Verify rollback to a previous build with compatible migrations. Revisit hosting if the limits or recovery window prove insufficient. Production deployment requires separate approval.
