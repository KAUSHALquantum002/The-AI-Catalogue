# TASK-0017 — Space Age preview

Phase 1 · done · Codex · 2026-12-30

Interpret the owner's design brief as a local prototype for the 30-entry browse view and its details. Preserve published data and the approved production design. Follow [ADR-0009](../decisions/0009-space-age-design.md). Verify offline rendering, responsive search and filtering, source visibility, keyboard access, contrast and reduced motion.

## Rejected prototype

The prototype used a warm paper surface, a fine grid behind white panels, rounded logo frames, a custom rocket illustration and line icons. Category colors remained on labeled chips. Product initials filled missing logo slots.

The prototype embedded Space Grotesk and IBM Plex Sans from Google Fonts. Prices and dates used system monospace.

## Verification

The first desktop capture showed a search icon taking the input's width. Namespaced the icon classes and verified the input width on each viewport. Chrome loaded both fonts offline and passed search, sorting, category counts, empty results, reset, Enter, Escape, focus return and reduced-motion checks. No horizontal overflow at 320, 390, 768, 1024 or 1440px or 200% CSS zoom. The tested text pairs reached at least 4.63:1. The orange selection with ink text measured 4.92:1 and the control outline on ivory measured 3.24:1.

[Before](../design/TASK-0015-home-1440.png) · [Desktop](../design/TASK-0017-home-1440.png) · [Mobile](../design/TASK-0017-home-390.png) · [Desktop detail](../design/TASK-0017-detail-1440.png) · [Mobile detail](../design/TASK-0017-detail-390.png)

All eight preview and hosting tests passed. Ruff, strict mypy, documentation and whitespace checks passed. The simulated hosted empty homepage returned HTTP 200 with the original image and no preview font. PostgreSQL shared memory was blocked in the sandbox and the authorized retry was declined. The full database suite remains pending for this iteration. Review the local design before deployment.

## Owner review and rollback

The owner rejected the Space Age design. Restored the browse template from 7b575f9 and the original glass artwork in the preview context. Removed the prototype templates and font bundle from the workspace. Retained the [30-entry research set](TASK-0016-landscape-review.md), source validation and category colors. The rebuilt offline HTML matched the earlier 30-entry build byte for byte.

All eight preview and hosting tests passed again. Ruff, mypy, documentation and whitespace checks passed. Chrome verified search, filters, sorting, keyboard focus, detail dialogs, five widths and 200% CSS zoom. [Restored desktop](../design/TASK-0017-restored-home-1440.png) · [Restored mobile](../design/TASK-0017-restored-home-390.png)

The restored design is local. The last full PostgreSQL run for this version passed all 20 tests during TASK-0016. No new database run or deployment followed the rollback.
