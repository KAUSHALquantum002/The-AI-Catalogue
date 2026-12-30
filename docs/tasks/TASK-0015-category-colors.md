# TASK-0015 — Category colors

Phase 1 · in-review · Project owner · 2026-12-30

The owner requested lime for plugins, orange for chatbots and clear category segmentation. Apply the palette to the shared browse grid and dialogs. Use category labels with a visible selected state, distinguish categories from publication status and leave unclassified products neutral. Verify both the local research preview and the production layout locally. Check contrast, keyboard operation, narrow widths and filtering. No database or publication changes.

## Design and scope

The [shared styles](../../templates/preview.css) apply a colored dot and text to each category filter and a pale background to the matching card and detail label. Filled filters use white text and a check mark for selection. All uses the existing blue selection. The pattern keeps the prices, provider marks and evidence status easy to read. Full-card colors would compete with those fields. The compact search hint fits at 320px.

The [preview records](../../templates/assets/research.json) assign Chatbot to ChatGPT, Claude and Jan, and Creative to Midjourney, Synthesia and OpusClip. The other categories use existing types. A chat capability does not change a plugin into a chatbot. These are presentation groups for the current collection, with no taxonomy migration. Public filters only show categories with matching published plans.

| Category | Accent | Label background | Text |
|---|---|---|---|
| Tools | #2563EB | #DBEAFE | #1E40AF |
| Chatbots | #EA580C | #FFEDD5 | #9A3412 |
| Creative | #DB2777 | #FCE7F3 | #9D174D |
| Models | #7C3AED | #EDE9FE | #5B21B6 |
| Plugins | #65A30D | #D9F99D | #3F6212 |
| APIs | #0D9488 | #CCFBF1 | #115E59 |
| Frameworks | #4F46E5 | #E0E7FF | #3730A3 |

## Verification

The sandbox blocked PostgreSQL shared memory. The first authorized run found a test counting a CSS selector as a card. Restricting the count to article elements fixed the assertion. The retry passed all 20 tests, migration drift, formatting, lint, type, package, compilation and documentation checks. The hosted simulation rendered both approved plans without the research directory. Editor login and preview returned 404.

Chrome checked the local preview and hosted simulation at 320, 390, 768, 1024 and 1440px and 200% CSS zoom. Category counts, search, reset, sorting, empty results, keyboard activation of details, Escape and focus return passed. Calculated label contrast was at least 6.06:1, selected text at least 7.08:1 and dots against white at least 3.09:1. Full assistive technology testing remains open.

[Previous desktop](../design/TASK-0013-home-1440.png) · [Updated desktop](../design/TASK-0015-home-1440.png) · [Mobile](../design/TASK-0015-home-390.png) · [Selected plugins](../design/TASK-0015-plugins-320.png) · [Desktop detail](../design/TASK-0015-detail-1440.png) · [Mobile detail](../design/TASK-0015-detail-390.png)

The owner can review the [local preview](../../README.md#catalogue-design-preview) before the next production deployment. The previous Vercel release remains active.
