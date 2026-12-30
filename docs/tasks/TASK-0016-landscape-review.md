# TASK-0016 — Landscape guide review

Phase 1 · in-review · Project owner · 2026-12-30

The supplied 2026 guide is a list of research leads. Following the catalogue population work, I selected ten products to reach the Phase 1 target of 30 preview entries. The [research file](../../templates/assets/research.json) stores the checked sources and dates. The preview uses existing display groups and keeps the research entries local. No hosted changes or new publications.

## Source checks

- 3D creation and licensing. [Meshy](https://www.meshy.ai/pricing) · [Tripo](https://www.tripo3d.ai/help/billing/free-plan-features-and-trial-information) · [Sloyd](https://www.sloyd.ai/pricing) · [Microsoft TRELLIS.2](https://github.com/microsoft/TRELLIS.2)
- Audio. [Suno](https://suno.com/pricing) · [ElevenLabs](https://elevenlabs.io/pricing)
- Legal and clinical documentation. [Harvey](https://www.harvey.ai/) · [Spellbook pricing](https://spellbook.com/pricing) · [Abridge](https://www.abridge.com/) · [Ambience Healthcare](https://www.ambiencehealthcare.com/)

The five free tiers have named offers and usage notes. The model license leaves compute pricing open. Spellbook requests a quote. Harvey, Abridge and Ambience Healthcare have no verified base rate in this review. Promotional prices, funding, rankings, adoption claims and third-party contract estimates remain outside the preview. Other guide candidates await a separate evidence review. The source validator permits the exact Microsoft repository path alongside the reviewed provider domains.

## Verification

The offline build rendered 30 distinct names and two published links. The sandbox blocked PostgreSQL shared memory. After formatting the source validator, the authorized retry passed all 20 Django tests, migration drift, dependency, lint, type, compilation and documentation checks.

Chrome verified category counts, sorting, search, reset, no results, keyboard activation, focus return and 200% CSS zoom at five viewport widths. The first browser check expected the previous alphabetical first entry. Updating that expectation to Abridge passed. Searching for “3D modeling” returned four entries. The [desktop](../design/TASK-0016-detail-1440.png) and [mobile](../design/TASK-0016-detail-390.png) Meshy dialogs show the terms and source. No new styles or controls were introduced. The owner can review the candidates via the [local preview](../../README.md#catalogue-design-preview).
