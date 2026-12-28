# Development phases

Status: proposed baseline v0.1 | 2026-12-28

## Product direction

Discover → Decide → Create. Prioritize useful, verified records and constraint-based discovery over catalogue size. The MVP includes public catalogue, basic filters, detail pages, comparison and an editorial maintenance workflow. No calendar estimates until capacity and stack are agreed. Each phase requires an explicit exit review; overlapping work is permitted only when dependencies and scope are documented.

## Phase 0 — Foundation and decisions

Deliverables:
- Define target users, representative search tasks, MVP scope and non-goals.
- Decide stack, hosting, database, search strategy, authentication for editors and budget through architecture decision records (ADRs). Prefer a modular monolith and relational data model unless evidence justifies otherwise.
- Establish environments, repository layout, lockfile, linting, formatting, type checks where applicable, automated tests, CI, secret handling, backup/restore and deployment rollback strategy.
- Define taxonomy, evidence rules, canonical IDs, design tokens and page wireframes.
- Start task tracker and documentation index.

Exit gate: a clean checkout can run a minimal application and tests using documented commands; CI passes; core architecture and schema decisions approved; no production secrets in the repository.

## Phase 1 — Catalogue and editorial foundation

Deliverables:
- Create entities for organizations, products, product versions/models, plans, price components, capabilities, use cases, integrations, geography, adoption metrics and evidence. Use stable IDs and explicit relationships; avoid duplicate listings for plans or aliases.
- Start with 20–30 representative products across entity types to exercise the schema; expand toward 100–300 recognized entries only after quality checks. Examples include assistants, media generators, coding tools, frameworks, model providers and plugins; inclusion is not endorsement.
- Build an editor workflow: draft → review → published → archived, corrections, duplicate detection, source capture, revision history and validation. Keep vendor submissions untrusted until reviewed.
- Public home, browse/search, product detail, category pages, filters for capability, type, platform, pricing and known origin; official links, evidence and verification dates.
- Display founding/origin, headquarters and parent organization separately; never infer hosting location or service availability from nationality.
- Preserve plan-level entitlements, limits, currency, region, billing intervals and company-reported user metrics. Unknown metrics display as undisclosed or not verified, as appropriate.
- Introduce stale-data review queue and manual re-verification; provisional freshness windows: pricing 30 days, capabilities 90 days, organization facts 180 days; adjust through evidence and operational capacity. A failed fetch never refreshes verification.

Exit gate: seed data contains all representative types; every published material claim has evidence or explicit unknown state; editor can correct and audit a record; filters and details pass end-to-end tests; no mock data appears as real.

## Phase 2 — Decision tools and MVP launch

Depends on Phase 1.
- Compare 2–4 products using equivalent dimensions, with plan selection and explicit non-comparable values.
- Add budget, platform, capability and access constraints; preserve selected filters in shareable URLs. Provide match, non-match and unknown states, with separate possible matches when evidence is incomplete.
- Explain matches and limitations using stored facts, not generated guesses. No universal score or sponsored influence.
- Add responsive and keyboard-accessible flows, metadata, canonical URLs, sitemap for substantive pages, feedback/correction form, operational logs, rate limits and privacy-conscious analytics.
- Conduct user testing on representative tasks; verify backup restoration, deployment rollback, security review and error handling.

Exit gate: users can browse → filter → compare → visit official site without an account; zero known release-blocking defects; source links and timestamps visible; test suite, accessibility review and release checklist pass. Launch is contingent on owner approval.

## Phase 3 — Intelligent discovery

- Natural-language query → structured constraints → deterministic eligibility → transparent preference scoring → evidence-based explanation.
- Let users inspect/edit interpreted constraints; distinguish hard requirements from preferences. Never invent matches or quietly relax requirements; show no exact match when appropriate.
- Test adversarial prompts, ambiguous budgets, unknown features, incompatible billing and stale claims. Use a curated query evaluation set and compare with deterministic baseline.
- Optional saved shortlists and preferences only after deciding authentication, retention and deletion policy.

Exit gate: evaluations demonstrate no known hard-constraint violations in the release test set, explanations cite stored facts, and service remains useful when the AI layer fails.

## Phase 4 — Stacks, workflows and creator showcases

- Reusable ordered workflow steps linked to catalogue product IDs, versions, plans and roles; include conventional software where relevant.
- Creator submissions with preview, original source, creator attribution, permission/license, disclosure, tools used, optional prompts, estimated cost and date. Mark self-reported stacks distinctly from independently checked claims.
- Moderation, reporting, takedown and media security before public submission; no scraped/reposted creator media without authorization.
- Defer social feed, followers, messages and comments until demand and moderation capacity justify them.

Exit gate: permission and moderation flows tested; product and creation pages link both ways; users can distinguish examples, estimates and verified facts.

## Phase 5 — Scale, vendor participation and intelligence

- Vendor claim/correction workflow with independent approval; historical pricing and capability change events; regional coverage; comparable benchmark methodology; API access and optionally MCP.
- Automate permitted source retrieval with queue, retries, rate limits, change detection and review; never auto-publish unverified extraction.
- Evaluate sponsored inventory, affiliate disclosure and paid data access; organic relevance remains independent of commercial relationships.
- Scale based on measured bottlenecks, not anticipated traffic; document operational cost and capacity.

Exit gate: audited publication and ranking separation, reliable refresh operations, documented API and cost controls, appropriate security and privacy review.

## Proposed measures

Track successful constraint-based discovery (user-confirmed or task-test success), verified field coverage, freshness by field, time to correct errors, zero-result rate, comparison completion and latency. Establish baselines before setting growth targets. Never equate click-through rate with correctness. Phase 2 is the proposed public MVP boundary; later features remain backlog, not implicit commitments.
