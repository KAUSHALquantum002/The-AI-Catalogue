# TASK-0004 — Free hosting review

Phase 0 · done · Codex · 2026-12-28

## Scope and decision

Compare free services against Django 5.2, Python 3.14 and PostgreSQL. Record the owner's zero-spend constraint, suitable preview options, limits and approval points in [ADR-0004](../decisions/0004-hosting-budget.md). The local scaffold uses a private database socket and local host names. The repository tracks GitHub origin/main.

## Provider review

| Option | Fit and limits |
|---|---|
| GitHub Pages | Static documentation or a project overview. Django requires a server runtime. GitHub also restricts business and commercial SaaS use. [Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages) · [Limits](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits) |
| Vercel Hobby | Supports Django Functions and Python 3.14 with explicit version selection. Personal or non-commercial use only. Exceeding limits can interrupt service. [Django](https://vercel.com/docs/frameworks/backend/django) · [Python](https://vercel.com/docs/functions/runtimes/python/python-version) · [Terms](https://vercel.com/legal/terms) · [Limits](https://vercel.com/docs/plans/hobby) |
| Neon Free | PostgreSQL with 1 GB database storage, 100 compute-unit hours monthly and 5 GB network transfer per project. Compute sleeps after five minutes. Restore history covers up to six hours or 1 GB of changes. [Plans](https://neon.com/docs/introduction/plans) |
| Supabase Free | PostgreSQL with 500 MB database storage and 1 GB file storage. Projects can pause after a week of inactivity. Free projects lack downloadable managed backups. [Pricing](https://supabase.com/pricing) · [Production guidance](https://supabase.com/docs/guides/platform/going-into-prod) |
| Render Free | Preview alternative with a web service that sleeps after 15 minutes and takes roughly a minute to wake. Local files are ephemeral and free databases expire after 30 days. [Free services](https://render.com/docs/free) |

## Verification and handoff

Reviewed provider documentation and inspected local settings, dependency lock and Git status. Vercel would need a WSGI or ASGI entry point, a supported dependency manifest, Python version selection and host configuration. Recheck pricing and usage terms before provisioning. This review involved documentation only. Live deployment, provider connectivity, restore tests and hosted CI remain unverified.

The owner can confirm whether a preview qualifies for Hobby and approve a provider pair when a hosted preview is needed. Local schema work can proceed independently.
