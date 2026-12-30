# TASK-0012 — First catalogue prices

Phase 1 · done · Project owner · 2026-12-30

Recheck the [research examples](../../templates/assets/research.json) and prepare two prices for [solo owner review](../decisions/0003-editor-access.md). The existing local editor accepts one base rate per plan. Verify the exact amounts, source links, dates and units in the draft view and confirm that anonymous visitors cannot see either draft. Use isolated PostgreSQL for the rehearsal. Production writes require separate approval.

## Editor fields

The first-party sources below were read on 2026-12-30. Enter that date as the observation date for these checks. Leave region empty for both offers. The editor displays it as “Not verified.” Taxes and regional availability remain unknown.

| Field | GitHub Copilot | GPT-Live-Transcribe |
|---|---|---|
| Provider | GitHub | OpenAI |
| Provider URL | https://github.com/ | https://openai.com/ |
| Product | GitHub Copilot | GPT-Live-Transcribe |
| Product URL | https://github.com/features/copilot | https://developers.openai.com/api/docs/models/gpt-live-transcribe |
| Slug | github-copilot | gpt-live-transcribe |
| Plan | Business | Realtime transcription |
| Amount | 19 | 0.017 |
| Currency | USD | USD |
| Unit | granted seat | minute of live audio |
| Interval | month | Leave empty |
| Price source | https://docs.github.com/en/copilot/get-started/plans | https://developers.openai.com/api/docs/models/gpt-live-transcribe |
| Draft reason | Record the monthly base charge for one granted seat. | Record the usage rate for live transcription. |

## Evidence and scope

- **GitHub Copilot Business** costs USD 19 per granted seat per month. The plan lists 1,900 AI credits per user per month in a shared pool. Extra usage can incur charges. The editor can capture the base rate today. The allowance needs a separate record. [Plans](https://docs.github.com/en/copilot/get-started/plans) · [Billing](https://docs.github.com/en/copilot/concepts/billing-and-usage/organizations-and-enterprises/billing)
- **GPT-Live-Transcribe** costs USD 0.017 per minute of realtime audio. “Realtime transcription” is a local label for this usage rate. Recorded files use a separate workflow. [Model](https://developers.openai.com/api/docs/models/gpt-live-transcribe) · [Pricing](https://developers.openai.com/api/docs/pricing) · [API credit currency](https://help.openai.com/en/articles/10421635-multicurrency-billing) · [Transcription guide](https://developers.openai.com/api/docs/guides/realtime-transcription)
- **GitHub Copilot Chat** requires an active Copilot subscription. The listing gives no standalone price. Keep the extension price unknown and defer entry until the editor supports integrations. [Marketplace listing](https://marketplace.visualstudio.com/items?itemName=GitHub.copilot-chat)

## Verification and handoff

The sandbox blocked PostgreSQL shared memory. The authorized retry ran migrations, found no migration drift and passed all 19 tests and configured checks in `sh scripts/check.sh`. The first standalone editor rehearsal used Django's default test host and failed to obtain the login CSRF cookie. A fresh run using localhost passed.

The authenticated Django test client submitted the table values through the existing editor with CSRF checks enabled. Both draft pages showed the expected decimal amounts, units, source URLs, observation date and unverified region. Anonymous requests returned HTTP 403 for the editor pages and 404 for the public price pages. The homepage still showed the empty state. The isolated cluster stopped after the check. This was a response-content check using the existing templates. No visual changes or production writes were made.

These are review candidates. Confirm the first-party prices and dates, then use the [solo editor](../../README.md) to review each draft. Before a live write, confirm the [hosting safeguards](../runbooks/vercel-neon.md), owner access and recovery targets. The hosted editor remains disabled. No production import or publication was attempted.

## Owner approval · 2026-12-30

The owner approved the two base prices for the first publication. The local command uses the existing forms and editorial services, requires owner authentication and separates review from final publication. Both records share one transaction. The hosted editor stays disabled. No authenticated Neon session is available in the workspace.

## Publication rehearsal · 2026-12-30

Added [publish_first_prices.py](../../scripts/publish_first_prices.py) for the approved records only. Excluded it from Vercel. The command checks migrations, locks the first run, refuses an existing catalogue and uses the solo owner account. It stops if evidence is 30 days old. The owner confirms the target and the two reviewed prices separately.

The first test harness imported the provisioning command too early. Corrected the harness to patch the password prompt before Django setup. The authorized retry used a private PostgreSQL 17.11 cluster, simulated prompts and a local database in place of Neon. Cancellation and an injected failure during the second publication rolled back both records and the new account. The successful run displayed both public prices and sources, returned 404 for the hosted editor and rejected a duplicate run. All 19 tests, migration drift checks, configured checks and separate Ruff and mypy checks for the command passed.

Restored a local custom-format dump into a separate database with pg_restore. Compared plan, product, revision and author IDs, price fields, source URLs, review reasons and timestamps. The rows matched and both listings appeared on the restored homepage. The cluster stopped. This verifies local recovery only.

The owner must use the [production runbook](../runbooks/vercel-neon.md) with the current private connection. The production recovery window, owner account and published pages remain unverified.

## First production attempt · 2026-12-30

The owner reached the AI-Cat target confirmation and password prompts. The script then reported a generic failure before showing the price review. The original cause is unknown. A fresh HTTPS check returned HTTP 200 with zero published plans.

The publication command now displays the specific password rule and retries in the same session. It authenticates an existing owner once and no longer requests a third password entry after provisioning. Missing permissions and database failures have separate messages. The local rehearsal rejected a mismatch and a short password, then completed publication without exposing the password. All 19 tests, lint, formatting, type and documentation checks passed. Cancellation, failure during the second write, duplicate protection and local restoration passed again. The owner must retry the updated command with the private connection.

## Live verification · 2026-12-30

The owner confirmed the two listings on the [homepage](https://aicatneon.vercel.app/). A separate HTTPS check returned HTTP 200 for the homepage and both linked plan pages. The displayed amounts, units and official source URLs matched the approved records.

- [GPT-Live-Transcribe](https://aicatneon.vercel.app/tools/plans/42371473-23b2-4ea5-8273-f1e10c47e01d/) shows USD 0.017 per minute of live audio.
- [GitHub Copilot Business](https://aicatneon.vercel.app/tools/plans/06aa94c9-71fc-4fcf-ba61-d73d6283ab06/) shows USD 19 per granted seat per month.

Both pages show the source observation and owner review on 30 Dec 2026. Region remains unverified. The hosted editor login returned HTTP 404. The next price review is due by 29 Jan 2027 under the 30-day window. Hosted recovery remains untested.
