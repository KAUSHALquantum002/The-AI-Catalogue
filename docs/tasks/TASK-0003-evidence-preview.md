# TASK-0003 — Source examples for the Pages preview

Phase 0 · in-review · Codex · 2026-12-28

## Scope

Use three source checks to test the proposed catalogue fields and show how to read a price or compatibility claim. Keep the examples dated and separate from future editorial records. The [catalogue contract](../decisions/0005-catalogue-contract.md) remains proposed.

The existing Pages workflow copies a plain HTML template. Use the approved Django renderer for both the local homepage and the Pages build. Verify that the static output matches the local response, contains only the homepage and fails on incomplete evidence. Keep normal CI offline for vendor sources.

## Evidence and implementation

Checked the [Copilot plan table](https://docs.github.com/en/copilot/get-started/plans) and [organization billing rules](https://docs.github.com/en/copilot/concepts/billing/usage-based-billing-for-organizations-and-enterprises), the [Copilot Chat listing](https://marketplace.visualstudio.com/items?itemName=GitHub.copilot-chat), and the [OpenAI model page](https://developers.openai.com/api/docs/models/gpt-live-transcribe) and [realtime guide](https://developers.openai.com/api/docs/guides/realtime-transcription). The separate extension price remains unverified.

The [preview fields](../data/preview-fields.md) define the three examples. Django validates the JSON and renders the homepage. The Pages workflow installs locked dependencies, runs preview tests and uploads just index.html. The build uses a temporary key and requires no database connection. No migrations or external data requests in CI.

## Verification

- `sh scripts/check.sh` passed with five tests, including PostgreSQL, byte-for-byte output parity and rejection of incomplete or unsafe data. The first sandbox run blocked PostgreSQL shared memory. The authorized retry passed and stopped the temporary cluster.
- Fixed a Ruff line-length and formatting failure in the URL configuration. Ruff, strict mypy, Django checks, package checks and compilation passed on rerun. Ruby parsed the workflow.
- Reviewed the [320px](../design/TASK-0003-home-320-evidence.png) and [1440px](../design/TASK-0003-home-1440-evidence.png) Chrome captures. Text and links fit. Native links use visible focus outlines, and the page uses a single column with fluid margins. Keyboard traversal, zoom and formal contrast checks remain pending.

## Handoff

The owner can review the local preview before pushing to main. The new hosted workflow remains unverified. The existing staged deployment records were preserved. Full schema and taxonomy review remains open.
