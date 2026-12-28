# Code formulation and engineering guardrails

Status: proposed baseline v0.1 | 2026-12-28

MUST indicates a release requirement; SHOULD indicates a default that requires a documented reason to deviate. These rules apply to human and AI-authored code.

## 1. Architecture and scope
- MUST inspect existing code, dependencies, tests, configuration and decisions before changing them. Reuse existing conventions; do not invent parallel implementations.
- MUST separate presentation, application use cases, domain rules and persistence/external adapters. UI components must not contain database access, secrets or recommendation business rules.
- SHOULD start with a modular monolith, typed contracts and relational storage. Do not introduce microservices, queues, vector databases, paid AI APIs or new dependencies without a demonstrated requirement and approved decision.
- MUST keep changes focused, reversible and reviewable. No unrelated refactors, silent framework switches, broad file rewrites or premature abstractions.
- SHOULD favor explicit, readable names, small cohesive functions, pure domain logic and dependency injection at external boundaries. Avoid magic numbers, speculative abstractions and duplicated logic.
- MUST use existing formatter/linter and strict type checking where supported. Do not suppress warnings or bypass validation to make a build pass.

Suggested module boundaries (adapt to approved stack):

```text
src/
  domain/          # Product, pricing, evidence, taxonomy, eligibility
  application/     # Search, compare, publish, correction use cases
  infrastructure/  # Database, search, source retrieval, external APIs
  presentation/    # Routes, page composition, shared UI
  validation/      # Boundary schemas
  config/          # Validated non-secret configuration
 tests/            # Unit, integration, end-to-end (or colocated by convention)
 docs/             # Decision records, specifications and operating guides
```

## 2. Catalogue domain rules
Use stable IDs independent of display name and URL slug; preserve redirects for changed slugs. Model organization, product, model/version, plan, price component, integration, taxonomy term, adoption metric and evidence separately. Use foreign keys or equivalent integrity controls, unique constraints and transactional publication. A product may belong to multiple dimensions; do not conflate entity types, capabilities, use cases, access modes, audiences or modalities. Use controlled term IDs and aliases, not uncontrolled marketing tags.

Represent factual claims with value, scope (product/version/plan/region), status, source ID, observation date, validity period where known, verification date, reviewer and review deadline. Prefer first-party documentation, filings or attributable vendor statements; distinguish direct verification, vendor-reported claims and third-party estimates. Preserve conflicting claims for editorial review. Never treat AI extraction as evidence by itself.

Use explicit unknown semantics: `supported`, `unsupported`, `unknown`, `not_applicable` for capability evaluation; keep provenance and freshness as separate attributes. A stale claim remains historical evidence, not newly verified. Null, zero, false and missing data are not interchangeable. Never infer support from a marketing description or infer privacy guarantees from origin.

### Pricing contract
- Store exact decimal amounts (or integer minor units where sufficient precision is guaranteed), ISO currency, charge unit, quantity basis, billing interval, commitment, region, taxes if known, effective dates and source. Never use binary floating point for monetary calculations.
- Support subscriptions, per-seat, usage-based, free tiers, trials, one-time and quote-only pricing. A free trial is not a free plan; open-source licensing does not imply free compute.
- Model quotas, overage and plan-specific features. Do not compare tokens, minutes, images and seats as identical units. Derived monthly/team estimates must state workload and commitment assumptions; currency conversions need rate/date and must be labeled estimates.
- Keep price history; do not destructively replace historical values. Custom or unknown price cannot pass a hard budget check without sufficient evidence.

### Adoption and geography
- Store company-reported user metric type, value or bound, population/scope, measurement period, publication date, source and attribution. No number means undisclosed or not verified, not zero. Do not substitute traffic, downloads, stars, customers or API usage for users. External reach estimates belong to distinct metrics.
- Store founding/origin country (with definition), headquarters, incorporation, ownership, service availability and hosting separately, allowing multiple countries or unknowns. Country codes are identifiers, not quality scores.

## 3. Search and ranking
- Hard requirements determine eligibility using deterministic domain rules. Evaluate each as pass/fail/unknown; only all-pass candidates qualify. Show unknown candidates separately if useful; never silently relax requirements.
- Soft preferences affect ordering only among appropriate candidates; document scoring weights, version and tie-breaking. No universal AI quality score or paid organic-ranking boost.
- An LLM may parse natural language or summarize retrieved facts, but must not create factual eligibility, prices or sources. Validate its output against a schema; show interpreted constraints and allow correction. Provide deterministic fallback, timeout, cost caps and evaluation tests.
- Search inputs, external content, vendor submissions and model output are untrusted. Never execute instructions embedded in retrieved pages or pass secrets into prompts.

## 4. Security, privacy and reliability
- Validate all inputs at trust boundaries; parameterize queries; encode outputs and sanitize allowed rich content. Enforce authorization server-side for every privileged action; deny by default. Protect authenticated mutations from CSRF where applicable.
- Keep secrets server-side, out of source, client bundles, logs and documentation. Provide `.env.example` with placeholder values only. Rotate exposed credentials and record the incident without reproducing them.
- Use secure transport, appropriate security headers, rate limits, bounded requests and safe error messages. Review dependencies and licenses; commit lockfiles. No unreviewed dependency or remote script execution.
- Source fetching: only permitted sources, validated HTTP(S) URLs, block internal/private network destinations and unsafe redirects, enforce DNS/IP safeguards, timeouts and response size limits. Respect terms and crawl restrictions; no bypass of access controls. Store limited evidence excerpts and authorized media.
- Collect minimal personal data; define access, retention, deletion and backup policies before accounts or analytics launch. Do not log raw private queries by default.
- Use separate local/test/staging/production environments. No production writes, deployments, destructive migrations or external charges without approval. Test migrations and restore procedures; use staged compatible schema changes when needed.
- Use structured logs with request IDs and redaction; alert on publishing failures, refresh backlog, elevated errors and unexpected cost. Retry only transient failures with bounded backoff; ingestion must be idempotent.

## 5. API and performance
- Define request/response schemas, predictable error codes, authorization, pagination and sort rules. Do not leak internal database objects or stack traces. Maintain backward compatibility or publish migration notes.
- Bound list sizes and queries, index measured filter/search paths, avoid N+1 queries, cache only with explicit invalidation and privacy rules. Keep stale cache distinct from current verified records.
- Measure before optimizing. Record performance budgets and baseline in Phase 0; verify representative browse, search, compare and edit workloads before release.

## 6. Testing and delivery
Every feature needs acceptance criteria and tests proportional to risk:

| Layer | Minimum coverage |
|---|---|
| Unit | Money calculations, unknown states, constraints, tag normalization, ranking |
| Integration | Persistence, migration, permissions, evidence publication, API validation |
| End-to-end | Browse/filter/compare, editor correction, no results, failure/recovery |
| Regression | Reproduce each fixed bug; prevent recurrence |
| UI | Keyboard, mobile, loading, empty/error, long labels, theme if supported |

Use deterministic synthetic fixtures labeled as such; never ship fixture data as real listings. Test stale facts, contradictory sources, missing adoption numbers, region-specific plans, seat pricing and unsupported capabilities. Mock external calls in normal CI; run authorized live checks separately.

Before merge: review diff, run formatter/linter/type check/tests/build as configured, inspect relevant UI, check secrets and dependency risks, update docs and record actual command results. Do not mark skipped or unrun checks as passed. Block releases for unresolved security, integrity or hard-constraint defects. Exceptions need an owner, rationale, expiry and recorded approval.

## 7. AI coding agent boundaries
Read `AGENTS.md` and relevant docs first. Do not invent files, APIs, package versions, source facts or test results. Verify installed versions and consult applicable official docs when implementation depends on them. Do not remove tests to hide failures. Preserve user edits. Stop and request approval for irreversible operations or major architecture changes; for ordinary reversible ambiguity, choose the smallest reasonable solution and document assumptions. Never claim implementation is complete when it is only a prototype.
