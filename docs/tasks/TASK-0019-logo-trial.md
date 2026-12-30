# TASK-0019 — Local Logo.dev trial

Phase 1 · in-review · Project owner · 2026-12-30

Implement the [approved local trial](../decisions/0010-logo-delivery.md) for the [17 candidates](TASK-0018-logo-review.md). Verify the default offline build, key validation, shared host exclusions, card and detail behavior and failure handling. Check the public homepage count without modifying the database.

## Implementation

The [local preview](../../README.md#optional-local-logo-trial) accepts `LOGO_DEV_PUBLISHABLE_KEY` with a `pk_` prefix. The URL builder checks the validated official hostname against the 17-domain list and requires the root path. Local marks take precedence. The template keeps trial images hidden until the card enters view and the image loads. A failed or stalled request removes both image slots after an error or ten seconds. Removing the variable and rebuilding restores offline output.

## Verification

The first strict mypy run flagged an untyped empty list in the test. Replaced the loop input with two explicit preview contexts. The sandbox blocked PostgreSQL shared memory. The authorized run with a temporary local cluster passed all 23 tests, dependency checks, Ruff, mypy, Django checks, compilation and migration drift checks. All 11 preview and hosting tests passed again after the browser fix. Both static builds succeeded. The default build contained no Logo.dev URLs.

The first Chrome test supplied a valid image in an error response and included the closed dialog in its card selector. Corrected both conditions. A subsequent check exposed a second request when opening the dialog after a card failure. Changed the observer to track the card and remove both image slots together. The scrolling test initially reached seven domains. Closing the dialogs explicitly and allowing more time between scrolls reached all 17.

Chrome intercepted all requests and used synthetic images. It verified lazy loading, successful card and dialog images, HTTP 404 and 429 responses, a stalled request, five viewport widths, keyboard focus, filters, search, reset, sorting and 200% zoom. [Desktop mock](../design/TASK-0019-mock-home-1440.png) · [Mobile mock](../design/TASK-0019-mock-home-390.png)

## Production and next review

The [public homepage](https://aicatneon.vercel.app/) returned two results, GPT-Live-Transcribe and GitHub Copilot. The homepage reads up to 30 published price revisions from Neon. Vercel excludes the research file and the preview route. The 28 research samples remain local. Seven have numeric price examples for a possible next review batch. ChatGPT Plus, Claude Pro, Midjourney Basic, Notion Business, OpusClip Free, Firecrawl Free and n8n Starter require fresh evidence checks and separate owner approval before publication.

No production writes or deployment took place. Real marks await a local publishable key and visual verification. No live logo requests were made.
