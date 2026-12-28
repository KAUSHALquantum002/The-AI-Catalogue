# Evidence examples for the static preview

The [example file](preview.json) supports Phase 0 review. Each row describes one provider offer, extension or model at the time of a source check. The [catalogue contract](../decisions/0005-catalogue-contract.md) covers future editorial records and stable identifiers.

| Field | Meaning and validation |
|---|---|
| name | Display name of the specific offer or artifact. |
| kind | A plan is a subscription offer, an extension adds functionality to a host, and a model performs a task through a service. These labels are provisional. |
| checked | ISO date the source was read. Update only after a fresh check. |
| source | HTTPS link to the official pricing page or marketplace listing. |
| price | Exact decimal string, three-letter currency and charge unit. Null means the separate price is unverified. |
| detail | Short paraphrase of the relevant entitlement, compatibility requirement or capability. |
| detail_source | Official HTTPS source for the detail. Use the listing URL again when it supports both fields. |

Review price and feature scope against the original source. Keep regional eligibility, tax treatment and other missing terms unknown. A dated example cannot establish a total budget match. The validator checks structure and allowed hosts offline. A reviewer must verify the claims and dates. Use a separate review for any new source domain.
