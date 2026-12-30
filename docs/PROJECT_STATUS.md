# Project status

Updated 2026-12-30 · Phase 1 — Catalogue and editorial foundation · [Phase 0 exit review](releases/phase-0.md)

## Active work

| Task | Status | Owner | Next action |
|---|---|---|---|
| [TASK-0001](tasks/TASK-0001-phase-zero.md) | done | Codex | Foundation records and local checks complete |
| [TASK-0002](tasks/TASK-0002-scaffold.md) | done | Codex | Follow the local setup in the [README](../README.md) |
| [TASK-0003](tasks/TASK-0003-evidence-preview.md) | done | Codex | Three evidence examples verified on GitHub Pages |
| [TASK-0004](tasks/TASK-0004-free-hosting.md) | done | Codex | Zero-spend hosting review complete. Provider choice pending. |
| [TASK-0005](tasks/TASK-0005-open-source-plan.md) | done | Codex | Record the personal open-source direction |
| [TASK-0006](tasks/TASK-0006-pages-preview.md) | done | Codex | [Static homepage](https://kaushalquantum002.github.io/The-AI-Catalogue/) verified on GitHub Pages |
| [TASK-0007](tasks/TASK-0007-schema-review.md) | done | Codex | Catalogue contract approved |
| [TASK-0008](tasks/TASK-0008-history-recovery.md) | done | Codex | [Local restore rehearsal](runbooks/history-recovery.md) passed with synthetic revisions |
| [TASK-0009](tasks/TASK-0009-solo-review.md) | done | Project owner | Solo editor access approved |
| [TASK-0010](tasks/TASK-0010-price-history.md) | done | Codex | Local plan editor and price correction verified |
| [TASK-0011](tasks/TASK-0011-vercel-neon.md) | done | Codex | Verified the empty production catalogue, editor restriction and CI for f34ed3a. |
| [TASK-0012](tasks/TASK-0012-first-prices.md) | done | Project owner | Both approved prices are live. Recheck the sources by 2027-01-29. |
| [TASK-0013](tasks/TASK-0013-catalogue-ui.md) | done | Project owner | Approved the homepage prototype for production. |
| [TASK-0014](tasks/TASK-0014-catalogue-rollout.md) | done | Codex | Verified production on 4d1ab95. Review the 18 research candidates before publishing. |
| [TASK-0015](tasks/TASK-0015-category-colors.md) | in-review | Project owner | Review the local category palette before deployment. |
| [TASK-0016](tasks/TASK-0016-landscape-review.md) | in-review | Project owner | Review ten additions from the landscape guide in the local preview. |
| [TASK-0017](tasks/TASK-0017-space-age-preview.md) | done | Codex | Restored the [previous design](design/TASK-0017-restored-home-1440.png) with all 30 preview entries after owner review. |
| [TASK-0018](tasks/TASK-0018-logo-review.md) | done | Project owner | Approved the [local logo trial](decisions/0010-logo-delivery.md) for 17 candidate domains. |
| [TASK-0019](tasks/TASK-0019-logo-trial.md) | done | Project owner | Approved the local trial and production rollout. |
| [TASK-0020](tasks/TASK-0020-research-release.md) | in-progress | Codex | Publish and verify the 28 approved research cards with the two live plans. |

## Project direction and decisions

The owner approved a [personal open-source project](decisions/0007-open-source.md) with zero spend on 2026-12-28. Business and catalogue pricing discussions are deferred. GitHub confirms the repository is public. The project license remains open.

The owner approved Django 5.2, Python 3.14 and PostgreSQL on 2026-12-28. Review the [MVP tasks](features/mvp.md) and remaining proposals.

- [Approved application](decisions/0001-application.md) and [approved storage with proposed search](decisions/0002-storage-search.md)
- [Approved solo editor access](decisions/0003-editor-access.md) uses one account and explicit owner review. [Vercel and Neon](decisions/0008-vercel-neon.md) are the selected hosts under the [zero-spend budget](decisions/0004-hosting-budget.md).
- [Approved catalogue contract](decisions/0005-catalogue-contract.md) and [field dictionary](data/catalogue-dictionary.md). The [homepage design](decisions/0006-design.md) is approved. Review the proposed vocabulary.

## Phase 1 work

The [local setup](../README.md) passed in a clean checkout of 3ddae50 with Python 3.14.4, Django 5.2.20 and PostgreSQL 17.11. GitHub Actions passed the application, documentation and Pages workflows for 5758be2. Review production secret handling before deploying the live application.

The [local editor](../README.md) supports one base price per plan. The [launch configuration](runbooks/vercel-neon.md) passed 19 local tests. The [public homepage](https://aicatneon.vercel.app/) now lists GPT-Live-Transcribe and GitHub Copilot Business. Both prices and their source links were verified after publication. See the [changelog](../CHANGELOG.md).

The [approved research set](../templates/assets/research.json) has 30 entries including two live plans. Confirm hosted recovery targets and review search and vocabulary proposals before further expansion.

## Documentation index

Start with [repository instructions](../AGENTS.md), [phase gates](DEVELOPMENT_PHASES.md), [engineering rules](CODE_GUARDRAILS.md), [UI guidelines](UI_UX_GUIDELINES.md) and [documentation workflow](DOCUMENTATION_WORKFLOW.md). The [research report](research-report.md) provides exploratory context.
