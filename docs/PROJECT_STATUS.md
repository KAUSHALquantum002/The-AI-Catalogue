# Project status

Updated 2026-12-28 · Phase 0 — Foundation and decisions · Local scaffold verified

## Active work

| Task | Status | Owner | Next action |
|---|---|---|---|
| [TASK-0001](tasks/TASK-0001-phase-zero.md) | done | Codex | Foundation records and local checks complete |
| [TASK-0002](tasks/TASK-0002-scaffold.md) | done | Codex | Follow the local setup in the [README](../README.md) |
| TASK-0003 | proposed | Codex | Draft field dictionary and taxonomy for schema review |
| TASK-0004 | proposed | Project owner | Confirm hosting constraints and editor staffing |

## Decisions pending

The owner approved Django 5.2, Python 3.14 and PostgreSQL on 2026-12-28. Review the [MVP tasks](features/mvp.md) and remaining proposals.

- [Approved application](decisions/0001-application.md) and [approved storage with proposed search](decisions/0002-storage-search.md)
- [Editor access](decisions/0003-editor-access.md) and [hosting and budget](decisions/0004-hosting-budget.md)
- [Catalogue contract](decisions/0005-catalogue-contract.md) and [design sketches](decisions/0006-design.md)

## Phase 0 exit work

The [local setup](../README.md) passed in a fresh source copy with Python 3.14.4, Django 5.2.20 and PostgreSQL 17.11. Git has no remote. Verify a clean Git checkout and run hosted CI once a host is selected. Review production secret handling before deployment.

Complete the schema review, validate tokens and wireframes, set performance budgets and record baselines. Document environment separation, backup, restore and rollback. Review every exit criterion before advancing.

## Documentation index

Start with [repository instructions](../AGENTS.md), [phase gates](DEVELOPMENT_PHASES.md), [engineering rules](CODE_GUARDRAILS.md), [UI guidelines](UI_UX_GUIDELINES.md) and [documentation workflow](DOCUMENTATION_WORKFLOW.md). The [research report](research-report.md) provides exploratory context.
