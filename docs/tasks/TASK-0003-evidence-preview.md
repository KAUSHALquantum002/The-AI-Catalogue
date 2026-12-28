# TASK-0003 — Source examples for the Pages preview

Phase 0 · in-progress · Codex · 2026-12-28

## Scope

Use three source checks to test the proposed catalogue fields and show how to read a price or compatibility claim. Keep the examples dated and separate from future editorial records. The [catalogue contract](../decisions/0005-catalogue-contract.md) remains proposed.

The existing Pages workflow copies a plain HTML template. Use the approved Django renderer for both the local homepage and the Pages build. Verify that the static output matches the local response, contains only the homepage and fails on incomplete evidence. Keep normal CI offline for vendor sources.
