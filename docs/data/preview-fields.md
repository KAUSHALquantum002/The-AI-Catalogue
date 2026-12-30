# Evidence examples for the static preview

The [example file](../../templates/assets/research.json) supports the [Phase 1 design preview](../tasks/TASK-0013-catalogue-ui.md). Each row describes one provider offer, extension or model at the time of a source check. The [catalogue contract](../decisions/0005-catalogue-contract.md) covers editorial records and stable identifiers.

| Field | Meaning and validation |
|---|---|
| name, provider, official | Product name, provider and official HTTPS page or marketplace listing. |
| kind | Application and plan default to Tools. Extension appears under Plugins. Model, API and framework use their own filters. |
| category | Optional display group for applications. Chatbot and Creative override the default Tools filter. Product type stays separate. A chat capability alone does not assign the Chatbot category. |
| slug, plan | Product slug and exact plan name identify a matching published price locally. Extensions without a price have an empty plan. |
| published_url | Optional verified public plan link for the offline snapshot. The connected preview uses the local plan ID instead. |
| capabilities, platforms, terms | Short labels and billing notes for the research preview. These are provisional descriptions. |
| icon, region | Local asset name and optional verified pricing region. Missing region displays as unverified. |
| checked | ISO date the source was read. Update only after a fresh check. |
| source | HTTPS link to the official pricing page or marketplace listing. |
| price | Exact decimal string, three-letter currency and charge unit. Null leaves the numeric amount unverified. |
| free_tier | Set to true only for a named free offer documented by the provider. It can accompany a null price when there is no explicit currency and amount. |
| detail | Short paraphrase of the relevant entitlement, compatibility requirement or capability. |
| detail_source | Official HTTPS source for the detail. Use the listing URL again when it supports both fields. |

Review price and feature scope against the original source. Keep regional eligibility, tax treatment and other missing terms unknown. A dated example cannot establish a total budget match. The validator checks structure and allowed hosts offline. A reviewer must verify the claims and dates. Use a separate review for any new source domain.
