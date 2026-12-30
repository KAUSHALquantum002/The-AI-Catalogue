# TASK-0007 — Catalogue schema review

Phase 0 · done · Codex · 2026-12-28

## Scope

Translate the [proposed contract](../decisions/0005-catalogue-contract.md) into a field dictionary and controlled vocabulary. Check that the three [preview examples](../../templates/assets/research.json) can be represented without losing billing units, source attribution or unknown values. Review the [MVP tasks](../features/mvp.md) for gaps. Owner approval precedes migrations.

## Findings

The [draft dictionary](../data/catalogue-dictionary.md) separates product identity from plans and source observations from editorial verification. It keeps platform and region requirements scoped to the same offer. It also supports an audit trail for corrections. The examples lack persistent IDs and reviewer assignments, so an editor must verify them before catalogue import.

## Verification and handoff

Checked the live preview and Actions results for 5758be2. A local Python check found three distinct example names, five unique sources and 14 unique taxonomy keys. Decimal arithmetic confirmed USD 95 in base fees for five seats and preserved the USD 0.017 rate. The extension price remained null. Reviewed the proposed fields against the MVP tasks. Documentation links and whitespace checks passed. This task changed documentation only.

The owner accepted ADR-0005 on 2026-12-28. The dictionary is the implementation reference and the vocabulary remains provisional. The owner confirmed solo staffing in [TASK-0009](TASK-0009-solo-review.md).
