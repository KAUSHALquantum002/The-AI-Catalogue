# ADR-0005 — Catalogue contract

Accepted · 2026-12-28 · Project owner approved ADR-0005 as the current schema baseline in this session.

The [field dictionary](../data/catalogue-dictionary.md) interprets this contract for implementation. The initial vocabulary is a working set for review.

## Identity and relationships

Assign immutable UUIDs to organizations, products, versions, plans, price components, integrations, terms, metrics, claims and sources. Keep unique public slugs and redirect former slugs. A product belongs to a provider and can have multiple versions and plans. Link integrations and terms through unique pairs. Keep founding country, headquarters, incorporation, ownership, availability and hosting as distinct relationships with dates and evidence.

Use a controlled vocabulary with stable term IDs, labels, definitions and aliases unique within each dimension. Start with entity type, capability, use case, platform, access, modality and audience. For example, transcription is a capability and meeting notes a use case. Review term changes with a migration map.

## Evidence and publication

Store typed claims with product, optional version and plan, region, validity interval, status, source reference, observation date, verification date, reviewer and review deadline. Validate that all scoped records belong to the product. Distinguish direct checks, company reports and external estimates. Keep conflicts and rejected revisions for review. Publish the approved revision and its evidence in one transaction.

Use supported, unsupported, unknown and not_applicable for capabilities. Missing evidence yields unknown. Keep freshness independent. Start with review windows of 30 days for pricing, 90 for capabilities and 180 for organization facts. Failed checks preserve the previous verification date.

Use exact decimals for amounts, with currency, unit, quantity, interval, commitment, region, tax status, quotas, overages and effective dates. Distinguish free plans, trials and quotes. Preserve historical prices. Store adoption metric type, bound, population, period, publication date and attribution. Keep reach estimates separate.

## Trade-offs and validation

A flat listing would simplify reads but lose plan scope and history. Validate the relational model against the [MVP tasks](../features/mvp.md). Test duplicate aliases, changed slugs, conflicting sources, expired claims and cross-plan eligibility. Revisit if the model cannot express a representative offer. Preserve IDs and historical revisions across migrations.
