# Public MVP proposal

Phase 0 · Proposed for owner review · 2026-12-28

## Who needs it

A developer evaluating an integration, a small team choosing a plan and an editor maintaining evidence are the initial audiences. Validate these hypotheses in task testing. The public flow runs from discovery to the official site without registration.

## Representative tasks and acceptance criteria

| Task | Observable result |
|---|---|
| Developer finds an API for transcription | Search by task, filter by API access and capability, then open the source for the relevant version. A missing capability claim stays unknown. |
| Team compares two plans for five seats within a monthly budget | Compare 2–4 products with selected plans. Show currency, units, commitment and workload assumptions. Quote-only prices and incompatible units cannot establish a budget match. |
| Buyer requires a platform and region | Every hard requirement must pass on the same eligible offer. Keep unknowns separate. A zero-result view preserves filters and offers explicit edits. |
| Editor corrects a price | Capture evidence and reason, review the change and publish atomically. The public value changes once and the previous value remains auditable. A rejected edit leaves publication intact. |

## Delivery boundary

The [personal open-source plan](../decisions/0007-open-source.md) defers commercial features. Product pricing remains part of the comparison experience.

[Phase 1](../DEVELOPMENT_PHASES.md) covers the catalogue, basic filters, detail pages and editorial workflow. Phase 2 adds comparison, explicit constraints, shareable URLs, corrections and release checks. Natural-language interpretation, personalized ranking, creator workflows and vendor automation belong to later phases. The MVP excludes user ratings and paid organic placement.

## Evaluation

Use clearly labeled synthetic cases in tests. Record whether each participant reached the correct outcome, including a justified no-match result. Track verified field coverage, freshness, correction time and latency. Establish baselines before setting performance targets.
