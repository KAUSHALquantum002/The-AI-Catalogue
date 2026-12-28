# Documentation and development workflow

Status: proposed baseline v0.1 | 2026-12-28

## 1. Purpose
Documentation is part of delivery, not a retrospective activity. A new developer or coding agent should be able to understand the current state, reproduce the application, identify why decisions were made and continue work without relying on chat history. Record meaningful steps, not every keystroke or private reasoning. Keep docs factual and distinguish proposals from approved decisions and implemented behavior.

## 2. Repository documentation map
The four baseline guides and `AGENTS.md` ship with this package. Create the following additional files progressively during Phase 0 and later phases; they are proposed paths, not existing files.

```text
AGENTS.md                         # Agent entry point
README.md                         # Setup, commands, architecture overview
docs/
  DEVELOPMENT_PHASES.md           # Scope and phase gates
  CODE_GUARDRAILS.md              # Engineering and data rules
  UI_UX_GUIDELINES.md             # Design and interaction rules
  DOCUMENTATION_WORKFLOW.md      # This guide
  PROJECT_STATUS.md               # Current phase, active tasks, next steps
  architecture/                   # System diagrams, contracts, data dictionary
  decisions/                      # Numbered ADRs
  features/                       # Feature specifications and acceptance criteria
  tasks/                          # Task-level implementation and verification logs
  design/                         # Component inventory, token reference, screenshots
  data/                           # Taxonomy, evidence policy, ingestion and review rules
  runbooks/                       # Deployment, rollback, restore, incident response
  releases/                       # Versioned release notes and gate reviews
CHANGELOG.md                      # User-visible changes by release
.env.example                      # Placeholder configuration; no secrets
```

Keep one authoritative location for each fact. Cross-link rather than copy. Use repository-relative links and versioned diagrams where appropriate. README must contain real, tested setup commands, environment requirements, test/build commands and links to key docs. Do not document speculative commands as runnable.

## 3. Lifecycle of every task

| Step | Required record |
|---|---|
| 1. Define | Task ID, objective, phase, scope/non-goals, acceptance criteria, dependencies |
| 2. Inspect | Existing modules/patterns, current state, constraints, relevant docs and risks |
| 3. Plan | Approach, affected files/contracts, test plan, assumptions and required approvals |
| 4. Implement | Meaningful changes, decisions, deviations and migration impact as they happen |
| 5. Verify | Actual commands, results, manual observations, screenshots if relevant, known failures |
| 6. Review | Diff, security/data impact, UI consistency, docs and acceptance-criteria checklist |
| 7. Handoff | Status, remaining issues, next concrete action and commit/PR reference if available |

Record work in `docs/tasks/TASK-0001-short-slug.md` (or link the equivalent issue tracker record). Update `PROJECT_STATUS.md` before ending a work session. For a small change, one concise task record suffices; avoid duplicated diary entries. Larger changes need linked specs and ADRs. Do not log credentials, private user content, raw sensitive prompts or hidden chain-of-thought.

Allowed task states: `proposed`, `ready`, `in-progress`, `blocked`, `in-review`, `done`, `deferred`. A task is done only after acceptance checks and required review; record skipped checks explicitly. Blocked tasks include blocker, owner and next action. A phase is not completed simply because code exists.

## 4. Copyable task template

```markdown
# TASK-0001 — Short title
- Phase:
- Status: proposed
- Owner:
- Created / updated: YYYY-MM-DD
- Related specification / ADR / issue:

## Objective and acceptance criteria
- [ ] Observable result

## Scope / non-goals

## Existing state and dependencies

## Plan and assumptions

## Implementation log
- YYYY-MM-DD — change, reason, files affected

## Verification
| Command or manual check | Result (pass/fail/not run) | Evidence / notes |
|---|---|---|
| | | |

## Security, data and UI impact

## Remaining issues / blockers

## Handoff and next step
- Commit/PR (if available):
- Next action:
```

## 5. Architecture decision records (ADRs)
Use `docs/decisions/0001-short-title.md`. Record important choices before implementing: stack, database, search, taxonomy changes, authentication, external services, ranking and privacy policies, design system changes. Routine implementation choices can stay in a task record. Never silently rewrite an accepted ADR; supersede it with a new record when decisions change.

```markdown
# ADR-0001 — Decision title
- Status: proposed | accepted | rejected | superseded
- Date:
- Decision owner / approval reference:

## Context and constraints
## Options considered
## Decision and rationale
## Consequences and trade-offs
## Migration / rollback implications
## Validation and revisit triggers
## Related records
```

## 6. Feature specification template

```markdown
# Feature — Title
- Phase / status / owner:
- Linked tasks and decisions:

## User problem and target audience
## User stories and non-goals
## Functional requirements and acceptance criteria
## Data model, sources and unknown states
## API / permission contracts
## UI flows and loading/empty/error/stale states
## Accessibility and responsive requirements
## Test cases, metrics and rollout / rollback
## Open questions
```

## 7. Data documentation and editorial changes
Maintain a data dictionary with field names, types, units, scope, null semantics, relationships, constraints, examples and source requirements. Record taxonomy changes with term ID, label, definition, aliases, reason and migration impact. Store field-level evidence and historical facts in the database or authorized evidence store, not solely in Markdown. The docs explain the rules; the audit trail records actual changes.

Each editorial revision must retain record ID, field/scope, old and new values, source URL or attributable reference, source publication/observation date, verification date, reviewer, reason and decision. Preserve review rejection and conflicts. A refresh attempt does not equal a verification. Do not copy full proprietary pages or confidential vendor information into the repo. Label synthetic examples clearly.

## 8. UI documentation
For each new component or modified interaction record purpose, variants, tokens, props, keyboard/focus behavior, responsive layout and all relevant states. Attach before/after screenshots for meaningful visual changes using sanitized data. Document design deviations and approval. Keep screenshot filenames descriptive (task ID, route, viewport, state). Never use a static screenshot alone as proof of functional behavior.

## 9. Status and handoff template

```markdown
# Project status
Updated: YYYY-MM-DD
Current phase:
Last accepted milestone:

## Active tasks
| ID | Status | Owner | Next action |
|---|---|---|---|

## Decisions pending
## Blockers and risks
## Last verified checks
## Next session priorities
## Links to recent changes
```

At session start read status, phase guide, applicable ADRs, relevant task and repository state. At session end update status with what actually changed and what remains. No claims that tests passed unless executed. If no repository access or credentials prevented a check, say so. Avoid declaring a milestone approved without approval.

## 10. Release and operational records
Release notes contain version, date, user-visible changes, breaking changes, migrations, known issues, source/data changes, test evidence and rollback instructions. Phase gate reviews reference each exit criterion and evidence. Operational runbooks document preconditions, exact tested commands, responsible roles, monitoring signals, recovery steps and escalation. Track incidents with timeline, impact, remediation and prevention; redact sensitive data.

## 11. Definition of done
- Acceptance criteria satisfied and linked to verification evidence.
- Code reviewed and configured checks executed; skipped/failed checks disclosed and release blockers resolved.
- Data integrity, security, performance and UI accessibility reviewed as applicable.
- Relevant README, data dictionary, API contracts, component docs and ADRs updated in the same change.
- Task and project status current; release notes updated for user-visible changes.
- No unrelated modifications or unapproved deployment; residual risks and next actions explicit.

Use concise, dated Markdown, relative links, fenced code with language hints and stable headings. Review documentation links and stale instructions during CI where practical. These templates are starting points; tailor detail to risk without skipping evidence or handoff.
