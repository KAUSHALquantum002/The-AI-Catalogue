# Project status

Updated 2026-12-28 · Phase 0 — Foundation and decisions · Local scaffold verified

## Active work

| Task | Status | Owner | Next action |
|---|---|---|---|
| [TASK-0001](tasks/TASK-0001-phase-zero.md) | done | Codex | Foundation records and local checks complete |
| [TASK-0002](tasks/TASK-0002-scaffold.md) | done | Codex | Follow the local setup in the [README](../README.md) |
| [TASK-0003](tasks/TASK-0003-evidence-preview.md) | in-review | Project owner | Review the three source examples before pushing the Pages update |
| [TASK-0004](tasks/TASK-0004-free-hosting.md) | done | Codex | Zero-spend hosting review complete. Provider choice pending. |
| [TASK-0005](tasks/TASK-0005-open-source-plan.md) | done | Codex | Record the personal open-source direction |
| [TASK-0006](tasks/TASK-0006-pages-preview.md) | done | Codex | [Static homepage](https://kaushalquantum002.github.io/The-AI-Catalogue/) verified on GitHub Pages |

## Project direction and decisions

The owner approved a [personal open-source project](decisions/0007-open-source.md) with zero spend on 2026-12-28. Business and catalogue pricing discussions are deferred. GitHub confirms the repository is public. The project license remains open.

The owner approved Django 5.2, Python 3.14 and PostgreSQL on 2026-12-28. Review the [MVP tasks](features/mvp.md) and remaining proposals.

- [Approved application](decisions/0001-application.md) and [approved storage with proposed search](decisions/0002-storage-search.md)
- [Editor access](decisions/0003-editor-access.md) needs staffing confirmation. [Hosting and budget](decisions/0004-hosting-budget.md) records the zero-spend decision and proposed preview.
- [Catalogue contract](decisions/0005-catalogue-contract.md) and [design sketches](decisions/0006-design.md)

## Phase 0 exit work

The [local setup](../README.md) passed in a clean checkout of 3ddae50 with Python 3.14.4, Django 5.2.20 and PostgreSQL 17.11. GitHub Actions passed the application, documentation and Pages workflows for 4b00996. Review production secret handling before deploying the live application.

Review the [preview fields](data/preview-fields.md) alongside the proposed catalogue contract. Complete the schema review, validate tokens and wireframes, set performance budgets and record baselines. Document environment separation, backup, restore and rollback. Review every exit criterion before advancing.

## Documentation index

Start with [repository instructions](../AGENTS.md), [phase gates](DEVELOPMENT_PHASES.md), [engineering rules](CODE_GUARDRAILS.md), [UI guidelines](UI_UX_GUIDELINES.md) and [documentation workflow](DOCUMENTATION_WORKFLOW.md). The [research report](research-report.md) provides exploratory context.
