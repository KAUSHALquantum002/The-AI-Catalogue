# TASK-0014 — Catalogue homepage and research expansion

Phase 1 · in-progress · Codex · 2026-12-30

The owner requested the [design rollout](../decisions/0006-design.md) and more entries. The previous Vercel deployment b90dfb6 passed both workflows and served the original homepage. Promote the shared grid on / using only published revisions, preserve the plan URLs and keep /preview/ and /editor/ private. Extend the local evidence set from nine to twenty records, with no change to the production schema or data. Verify the packaged assets, responsive browse, filters, detail links, empty and failure states, local checks, CI and live HTTPS.

## Scope and evidence

The owner approved deploying the design and continuing data collection. The attached list supplied candidates. Rechecked the following first-party pages and added the records to the [local evidence file](../data/preview.json). The 18 research entries await owner review. The preview distinguishes a named free tier from a verified numeric zero and preserves annual billing terms. No production writes or migrations were needed.

- Assistants and media. [Jan](https://www.jan.ai/) · [Synthesia](https://www.synthesia.io/pricing) · [OpusClip](https://www.opus.pro/pricing)
- APIs and automation. [Firecrawl](https://www.firecrawl.dev/pricing) · [Tavily](https://www.tavily.com/pricing) · [OpenRouter](https://openrouter.ai/pricing) · [n8n](https://n8n.io/pricing/)
- Frameworks. [LangGraph](https://docs.langchain.com/oss/python/langgraph/overview) · [CrewAI](https://docs.crewai.com/en/introduction)
- WordPress plugins. [Weglot](https://wordpress.org/plugins/weglot/) · [AI Engine](https://wordpress.org/plugins/ai-engine/)

The homepage and local preview share the grid, search, type filters, sorting and native detail dialogs. Public cards use the published query and retain plan links. Only the two known products have a type and icon mapping, checked against their slug and official URL. Unknown products show their provider and available price evidence. The shared artwork and two marks moved into templates/assets for Vercel packaging. The other marks and the research file remain under docs. The public query is capped at 30 plans.

## Verification

The initial database run was blocked by sandbox shared memory restrictions. The authorized PostgreSQL run passed all 20 tests and migration drift, formatting, lint, type, package, documentation and compilation checks. The hosted simulation packaged only catalogue and templates with the two approved plans supplied to the query. It rendered two cards, the hero and both marks without docs. The local preview and editor login returned 404 in hosted mode.

Chrome checked both versions at 320, 390, 768, 1024 and 1440px and 200% CSS zoom. Search, filters, sorting, empty results, reset, Enter and Escape, focus return and image loading passed. [Desktop](../design/TASK-0014-home-1440.png) · [Mobile](../design/TASK-0014-home-390.png) · [Desktop details](../design/TASK-0014-detail-1440.png) · [Mobile details](../design/TASK-0014-detail-390.png)

Verify production after the push. If the homepage fails, restore the previous compatible deployment b90dfb6 using the [runbook](../runbooks/vercel-neon.md). No database rollback is needed for the UI.
