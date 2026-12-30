# TASK-0020 — Approved research release

Phase 1 · in-progress · Codex · 2026-12-30

The owner approved publishing the 28 research samples and the [Logo.dev trial](../decisions/0010-logo-delivery.md) after local review. Display the dated research separately from published Neon revisions on the same homepage. Keep the two live price pages, source dates, unknowns and free-tier distinctions. Use the existing Django template bundle and leave the editor private. No changes to Neon or its publication workflow.

Check the packaged site, production URL, category counts, sources and plan links. Restore the previous Vercel deployment if the release fails.

## Release checks

Moved the approved evidence and six additional local marks into the existing Vercel template bundle. The homepage overlays live prices by slug, plan and official URL. The two published snapshots stay out of the public results if their live revisions are absent. The research entries retain dated source links and separate labels. Changes to the bundled records require owner review before deployment.

All 24 tests passed against isolated PostgreSQL. Dependency, Ruff, mypy, Django, compilation, documentation and migration checks passed. The hosted simulation without the docs tree returned 30 cards, 28 research labels, two plan links and nine local marks. The editor login and preview returned 404. Chrome passed search, filters, sorting, keyboard focus, dialogs, five viewport widths and 200% zoom. [Desktop](../design/TASK-0020-release-home-1440.png) · [Mobile](../design/TASK-0020-release-home-390.png)

The optional production key is configured separately in Vercel. The public page uses the name-only treatment for missing marks when the key is absent or malformed. Verify the deployed page and key status after pushing.
