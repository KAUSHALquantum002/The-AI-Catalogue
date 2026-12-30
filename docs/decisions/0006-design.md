# ADR-0006 — Design direction

Accepted for the catalogue homepage · 2026-12-30 · The owner approved deploying the reviewed preview to Vercel. The [rollout](../tasks/TASK-0014-catalogue-rollout.md) uses the preview's system font, light palette, larger heading, compact type filters and detail dialogs. Other page sketches remain proposals.

Use the [light semantic tokens](../UI_UX_GUIDELINES.md) as the first prototype palette, with system sans, 16px body, 14px secondary text, 32px headings, 16–32px gutters and a 1440px maximum width. Use a shared token source and native controls. A custom font would require separate brand review and loading tests.

## Page sketches

The reading order below applies on mobile. Desktop browse places filters beside results.

| Page | Content order |
|---|---|
| Home | Purpose → task search → categories → evidence method |
| Browse and category | Search → filters → applied selections → count and sort → results → pagination |
| Detail | Identity and official link → capabilities → plans → integrations → organization and adoption → evidence history |
| Compare | Product and plan selectors → aligned fields and sources → remove or replace |
| Editorial | Status → fields and evidence → change preview → review action → history |

Use a labeled filter drawer on mobile with focus return. Stack comparison fields on narrow screens. Keep sources beside claims and show unknown and stale states in text. Preserve selections through errors and provide retry.

Validate contrast, keyboard navigation, long labels, missing logos, all data states, 200% zoom and the five guideline widths before adopting tokens. Revisit layout if qualifiers clip. Restore the previous shared token set if a later change fails review.
