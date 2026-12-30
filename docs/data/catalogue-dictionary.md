# Catalogue field dictionary

Phase 0 · Implementation reference for the accepted [ADR-0005](../decisions/0005-catalogue-contract.md). This describes the intended PostgreSQL records. The [preview](preview-fields.md) supplies examples for review.

## Identity and scope

Every entity has an immutable UUID primary key. Names and slugs can change. Required fields are listed without a question mark. Optional fields marked `?` carry no value when unknown. An absent region never implies worldwide availability. Use UTC timestamps for events and calendar dates for source checks.

| Record | Fields and constraints |
|---|---|
| Organization | `name` text, `official_url` HTTPS URL, `parent_id?` organization reference. Ownership evidence is separate from the provider relationship. |
| Product | `provider_id` organization reference, `name` text, `slug` unique text, `type_id` entity term, `official_url` HTTPS URL. Preserve old slugs as redirects to the same ID. |
| Version | `product_id`, `version_label` text, `released_on?` date. Unique per product and label. |
| Plan | `product_id`, `name` text, `offer_kind` enum covering free tier, trial, subscription, usage, one-time and quote. A trial records its own duration and renewal terms. |
| Product term | `product_id`, `term_id`, `claim_id`, `direction?` input or output for modalities. Keep plan and version scope on the claim. |
| Integration | `product_id`, `host_id` product reference, `publisher_id` organization reference, `listing_key` text, `listing_url` HTTPS URL. Unique host and listing key. Record compatibility by version and access requirements by plan. |
| Geography | `subject_id` organization or product reference, `role` enum, `country_code` country identifier, `definition?` text. Roles include origin, headquarters, incorporation, ownership, service availability and hosting. Multiple countries allowed. |

## Claims and evidence

| Record | Fields and constraints |
|---|---|
| Source | `url` HTTPS URL, `publisher` text, `source_kind` enum, `published_on?` date. Keep only permitted excerpts. |
| Claim | `product_id` or `organization_id`, `field` controlled key, `value` typed by field, `plan_id?`, `version_id?`, `region?`, `valid_from?`, `valid_until?`. Plan and version must belong to the same product. Use an inclusive start and exclusive end. |
| Evidence | `claim_id`, `source_id`, `observed_on` date, `attribution` direct check, vendor report or third-party estimate, `relationship` supports or contradicts, `verified_on?`, `reviewer_id?`, `review_due?`. Multiple sources may support or contradict a claim. |
| Revision | `record_id`, `field`, `scope`, `old_value`, `new_value`, `evidence_ids`, `reason`, `actor_id`, `decision`, `recorded_at`. Preserve rejected changes and competing claims. Publish approved changes atomically. |

Capability values are `supported`, `unsupported`, `unknown` and `not_applicable`. A missing source yields unknown. A past review deadline marks evidence stale without changing its historical value. Set provisional review intervals from verification at 30 days for prices, 90 for capabilities and 180 for organization facts. A failed check preserves the previous date.

## Commercial and adoption facts

| Record | Fields and constraints |
|---|---|
| Price component | `claim_id`, `amount` exact decimal, `currency` ISO code, `quantity` positive decimal, `unit` controlled charge unit, `billing_interval?`, `commitment?`, `tax_status?`. A charge can apply to a plan or a directly billed product. Quote-only offers have no numeric amount. |
| Allowance | `claim_id`, `quantity` decimal, `unit`, `reset_interval?`, `allocation_basis`, `pool_scope?`, `overage_price_id?`. Track the contribution per user separately from the shared pool. |
| Adoption metric | `claim_id`, `metric_type`, `value?` decimal, `bound?` exact, lower or upper, `population`, `period_start?`, `period_end?`, `reported_by`. Missing values remain unknown. Keep users, customers, downloads and estimated reach distinct. |

## Proposed vocabulary

Term keys below are stable review labels. Assign persistent IDs on approval. Match aliases only within their dimension. Preserve retired IDs and document replacements before migrating records.

| Key | Label | Definition | Alias |
|---|---|---|---|
| entity.application | Application | End-user software | App |
| entity.model | Model | A named model that performs a task | — |
| entity.api | API | A callable service interface | — |
| entity.extension | Extension | Adds functionality to a host application | Plugin |
| entity.framework | Framework | Reusable development library or toolkit | — |
| entity.service | Service | Managed infrastructure or hosted offering | — |
| capability.code-assistance | Code assistance | Suggests or explains code | Coding assistant |
| capability.transcription | Transcription | Converts speech into text | Speech to text |
| use-case.live-captions | Live captions | Display text during a live event | — |
| platform.vscode | Visual Studio Code | Host editor | VS Code |
| access.api | API access | Programmatic access to a product | — |
| modality.audio | Audio | Sound input or output, with direction recorded separately | — |
| modality.text | Text | Written input or output, with direction recorded separately | — |
| audience.developer | Developer | Software development audience | — |

Proposed charge units include `granted_seat`, `live_audio_minute` and `ai_credit`. The interval belongs to the price or allowance. Each provider defines its own credit unit, so keep the provider and plan in scope when comparing usage.

A product can have several terms. Keep capabilities, use cases, access, platforms and audiences independent. A model offered through an API can have an API access term without a second listing.

## Review against the preview

- Copilot Business is a plan of GitHub Copilot. Its seat charge and shared allowance require different records. Five seats imply USD 95 in monthly base charges. The full cost depends on usage, taxes and applicable terms.
- Copilot Chat has a marketplace key and a host relationship. Its subscription requirement is a separate claim. The unknown standalone price stays empty.
- GPT-Live-Transcribe has a model identity and a usage price per minute of live audio. Preserve the decimal amount exactly and keep recorded-file rates separate.

The preview has no persistent IDs, reviewer assignments or regional scope. Build reviewed records from the sources before importing to the future catalogue. See the [solo editor proposal](../decisions/0003-editor-access.md) for the review steps.
