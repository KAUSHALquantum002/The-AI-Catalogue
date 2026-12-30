# TASK-0013 — Catalogue design preview

Phase 1 · in-review · Project owner · 2026-12-30

Build a local, responsive browse and detail prototype under [ADR-0006](../decisions/0006-design.md) for owner review. Use the approved catalogue contract and the existing Django read path. Include the two published plans and seven source-backed research examples. Give plugins their own filter and preserve unknown prices. The static build must run offline and the local database preview must use published revisions only. Check search, filters, sorting, no matches, price evidence, keyboard operation, layout and production isolation.

The current price schema supports one base price per plan. The preview can show additional research fields with source attribution. Samples stay in the research file and cannot create database records. The prototype uses a larger hero heading and a compact horizontal filter bar for the small collection. These are review choices. The public design, additional schema and publication of more records require separate decisions.

## Design and data

The [preview](../../templates/preview.html) uses a searchable grid, type buttons, sorting, native detail dialogs and a short source guide. Search covers provider, name, plan, description, capability and platform. Filter state stays in the URL. A clear action restores the full set. The slash key focuses search. The [styles](../../templates/preview.css) use the proposed light palette, system type, 44px controls and a visible focus outline. The grid uses three, two or one column. The generated glass illustration and provider favicons retrieved through Google's favicon service are embedded locally. Provider marks remain subject to brand review before public use.

The [research file](../../templates/assets/research.json) records the sources checked on 30 Dec 2026. The [field notes](../data/preview-fields.md) explain blank values. The two [published prices](TASK-0012-first-prices.md) have live links. Four candidate tools have source-backed subscription examples. Three VS Code plugins have unknown standalone prices. The 30-day price window flags stale entries.

- [ChatGPT Plus](https://help.openai.com/en/articles/6950777-what-is-chatgpt-plus) · [Claude Pro](https://support.claude.com/en/articles/8325606-what-is-the-pro-plan) · [Midjourney plans](https://docs.midjourney.com/hc/en-us/articles/27870484040333-Comparing-Midjourney-Plans) · [Notion pricing](https://www.notion.com/pricing)
- [Copilot Chat](https://marketplace.visualstudio.com/items?itemName=GitHub.copilot-chat) · [Continue](https://marketplace.visualstudio.com/items?itemName=Continue.continue) · [Cline](https://marketplace.visualstudio.com/items?itemName=saoudrizwan.claude-dev)

The [offline build](../../scripts/build-preview.sh) renders a single HTML snapshot. The local Django route /preview/ reads the same bounded published query as the homepage. A match on slug and plan replaces the sample price, source and review fields. Other published plans appear with available fields. Research descriptions stay in the preview file. The hosted route returns 404. The production site keeps its existing layout. No migration or write is needed.

## Checks and review

The initial static build imported Django models too early. Moving the import after setup fixed the build. The first Chrome keyboard check omitted the Enter character. The corrected key events opened the dialog and Escape restored focus. Verified plugin filtering, query persistence on refresh, sorting, empty results, reset and 200% CSS zoom. Chrome at 320, 390, 768, 1024 and 1440px showed no horizontal overflow on the grid or detail dialog. Calculated contrast was at least 4.76:1 for the tested text pairs and 3.25:1 for control borders on white. Full assistive technology testing remains open.

[Desktop grid](../design/TASK-0013-home-1440.png) · [Desktop detail](../design/TASK-0013-details-1440.png) · [Mobile grid](../design/TASK-0013-home-390.png) · [Mobile detail](../design/TASK-0013-details-390.png)

The authorized temporary PostgreSQL run passed 20 tests, including the published price override, draft isolation and hosted route restriction. The local database failure path uses the existing 503 retry page. The offline bundle loads all entries at once. The owner can review the [preview instructions](../../README.md) before deciding on a public design and further data fields.

## Local review before committing · 2026-12-30

Added [a local launcher](../../scripts/preview-local.sh) for the Django development server on 127.0.0.1:8137. It uses an isolated temporary PostgreSQL socket and runs migrations locally. The sandbox blocked shared memory, so the authorized retry started the server. The homepage and /preview/ returned HTTP 200. The preview showed nine cards and the local homepage had zero published prices. A temporary HTML comment appeared on refresh without a manual restart. Removed the comment after testing. The launcher is excluded from Vercel.
