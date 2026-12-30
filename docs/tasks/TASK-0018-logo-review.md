# TASK-0018 — Logo provider and domain review

Phase 1 · done · Project owner · 2026-12-30

Compare free logo delivery options and identify safe candidates for a local trial. See [ADR-0010](../decisions/0010-logo-delivery.md) for the proposal.

## Domain audit

The preview validates `official` URLs against an allowlist. The public homepage matches the product slug and official URL for its two local marks. The product model stores `official_url` as a URL field.

The 30 preview rows include nine with local icons and 21 without. These 17 direct domains are candidates for visual verification.

| Product | Domain |
|---|---|
| Jan | jan.ai |
| Synthesia | synthesia.io |
| OpusClip | opus.pro |
| Firecrawl | firecrawl.dev |
| Tavily | tavily.com |
| OpenRouter | openrouter.ai |
| n8n | n8n.io |
| CrewAI | crewai.com |
| Meshy | meshy.ai |
| Tripo AI | tripo3d.ai |
| Sloyd | sloyd.ai |
| Suno | suno.com |
| ElevenLabs | elevenlabs.io |
| Harvey | harvey.ai |
| Spellbook | spellbook.com |
| Abridge | abridge.com |
| Ambience Healthcare | ambiencehealthcare.com |

Hold LangGraph for review because `langchain.com` may return the LangChain mark. Keep Weglot and AI Engine on the name-only treatment because their links point to `wordpress.org`. The TRELLIS.2 link points to a Microsoft repository on `github.com`. Verify a product-specific mark before adding any of these four.

## Verification and handoff

Reviewed the provider documentation linked in ADR-0010. Parsed `templates/assets/research.json` with Python and checked the hostnames against `catalogue/preview.py`. No image requests or visual checks were made. This review changes documentation only. Application tests and deployment were outside scope.

The first inventory check flagged two hostnames written as platform names. Added the literal hosts and reran the check. All 17 candidates and four held entries matched the preview. Documentation links and whitespace checks passed.

The owner approved the [local trial](TASK-0019-logo-trial.md) for the 17 candidates. Public use requires separate review.
