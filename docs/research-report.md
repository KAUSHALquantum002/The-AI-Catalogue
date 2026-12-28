# The AI Catalogue: Exploratory Product Strategy

## Strategic thesis

The opportunity is not to build **another AI tools directory**. The web already has large directories, launch platforms, review sites, model hubs, and vendor-specific marketplaces. Futurepedia advertises more than 5,000 indexed AI tools and exposes categories, comparisons, ratings, pricing labels, and a “Verified” filter; TopAI.tools says it indexes more than 23,000 tools and lets users describe a task rather than only browse categories; Toolify ranks products using measures such as estimated monthly website traffic; Product Hunt is optimized around launches and community attention; G2 and Capterra focus more on business-software reviews and comparisons. citeturn231509search5turn231509search6turn231509search7turn231509search9turn231509search1turn231509search4

At the same time, AI discovery is spreading into ecosystem-specific marketplaces. Hugging Face says its Hub now contains more than 3 million models, 1 million datasets and 2 million Spaces; Anthropic's Claude Marketplace says it contains more than 2,000 connectors and plugins; ChatGPT now has a plugin directory; and Google's Gemini experience includes discovery and management of connected third-party apps. These systems are useful, but each largely represents one ecosystem or one type of artifact. citeturn634730search10turn634730search12turn634730search13turn634730search14

**My recommendation is therefore to define The AI Catalogue as a decision system rather than a directory.**

The core promise should be something close to:

> **Tell us what you need, your constraints, and what you already use. We will show you the AI options that actually fit—and explain why.**

That distinction matters. Existing directories are very good at answering *“What AI image generators exist?”* The stronger opportunity is answering questions such as *“What AI image generator supports API access, commercial use, EU data residency, team collaboration, under $100/month, and integrates with Figma?”* or *“What coding agent can run locally, supports MCP, works with GitHub Enterprise, and does not train on my company data?”*

That positioning also avoids competing purely on catalogue size. Toolify, TopAI.tools, Futurepedia and TAAFT-style directories already have enormous inventories, so attempting to win through “we have 40,000 tools instead of 30,000” creates a difficult data-maintenance race and does little to improve user decision quality. citeturn231509search5turn231509search6turn231509search7turn634730search5

The defensible asset would instead become **structured, historical, source-backed product intelligence**: what a product can do, what it costs, where it works, what restrictions apply, which integrations it supports, how those facts changed, and when they were last verified.

## Competitive landscape and the gap worth pursuing

Current discovery products fall into several overlapping models.

| Product / ecosystem | Strongest capability today | Limitation The AI Catalogue could exploit |
|---|---|---|
| Futurepedia | Curated AI discovery, categories, comparisons and ratings | Still largely directory/category oriented rather than rigorous constraint solving. citeturn231509search5 |
| TopAI.tools | Large catalogue plus natural-language task search and filters | Discovery breadth is strong; structured procurement/compliance constraints are less central to its proposition. citeturn231509search6 |
| Toolify | Massive catalogue and popularity rankings based partly on monthly website traffic | Traffic is useful evidence of popularity but is not evidence that a product is the best fit for a particular user's requirements. citeturn231509search7 |
| Product Hunt | Excellent launch discovery and early-adopter community signals | Rankings are launch-centric; Product Hunt says its homepage score incorporates upvotes and other factors that it does not fully disclose to prevent gaming. citeturn231509search8turn231509search9 |
| G2 | Deep business-software comparisons backed by verified reviews | G2 is broader software infrastructure rather than an AI-native knowledge graph; its rankings combine satisfaction and market-presence signals. citeturn231509search0turn231509search2 |
| Capterra | Large review base, comparisons and software shortlists | Its Shortlist methodology combines recent user ratings with web-search interest, which is useful for software selection but different from constraint-specific AI recommendations. citeturn231509search3turn231509search4 |
| Hugging Face | Extremely deep discovery for models, datasets and AI applications | Primarily an ML/model ecosystem rather than a universal catalogue spanning SaaS tools, APIs, frameworks and plugins. citeturn634730search10 |
| Claude / ChatGPT / Gemini marketplaces | Native discovery of integrations inside major AI platforms | Ecosystem-specific rather than vendor-neutral. citeturn634730search12turn634730search13turn634730search14 |

The important gap is therefore **not information availability; it is information normalization**.

Pricing is expressed as monthly subscriptions, annual subscriptions, seats, credits, tokens, API calls, GPU-hours, images, seconds of video, transcription minutes or combinations of those. Popularity can mean website visits, downloads, GitHub stars, paying customers, registered users, weekly active users or API traffic. “Free” can mean permanently free, limited credits, open source but expensive to self-host, free for individuals, or a temporary trial.

That makes direct comparisons deceptively difficult.

A particularly useful example is user counts. OpenAI's December 2026 Public Benefit Impact Report says more than **1.2 billion people use its products each week**. Anthropic's prospectus, by contrast, reports enterprise customers at revenue thresholds—more than 11,900 customers above $100,000 annualized revenue, more than 1,900 above $1 million and approximately 250 above $10 million as of September 30, 2026. Those figures are valid, but they measure completely different things and should never be presented in a single undifferentiated “users” column. citeturn541891search13turn541891search14

I would therefore treat **data semantics** as part of the product.

Instead of:

**Users: 1.2B**

store:

**Metric:** weekly active product users  
**Value:** >1.2B  
**Reported by:** OpenAI  
**Report date:** December 2026  
**Scope:** OpenAI products  
**Verification:** first-party  
**Source:** company impact report

And when there is no first-party figure:

**Users: Undisclosed**

That is much stronger than inserting Similarweb traffic, app downloads or an analyst estimate and pretending it represents users. External estimates can still be useful, but they should live in a separate field such as **Estimated reach**, with methodology and provenance clearly shown.

## Taxonomy and data model

A catalogue spanning ChatGPT, PyTorch, LangChain, an MCP server, Midjourney, Hugging Face, ElevenLabs and a niche browser extension cannot use a single flat category such as “AI tool.” The entities differ fundamentally.

I would begin with an explicit **entity type**:

**Application / SaaS, Model, Model provider, API, Framework / SDK, Agent platform, Infrastructure service, Plugin / connector, MCP server, Developer tool, Dataset / resource.**

This mirrors the reality that modern AI ecosystems expose different primitives. MCP, for example, formally distinguishes tools, resources and prompts, while Hugging Face separately models models, datasets and Spaces. citeturn541891search0turn541891search1turn634730search10

Then treat everything else as orthogonal dimensions rather than forcing products into one category tree.

A useful product record would contain:

```text
Identity
name
vendor
canonical URL
entity type
short description
status
launch date

Capabilities
primary jobs
secondary jobs
input modalities
output modalities
agentic capability
tool use
web access
memory
RAG
fine-tuning
image/audio/video generation
code execution

Audience
consumer
creator
developer
startup
SMB
enterprise
education
research

Access
web
iOS
Android
desktop
API
CLI
SDK
self-hosted
cloud-hosted

Integrations
GitHub
Slack
Google Workspace
Microsoft 365
Notion
Zapier
MCP
etc.

Commercial
pricing model
plans
seat price
usage price
free tier
trial
enterprise pricing
currency
billing interval

Models
underlying model/provider
context window
open/closed weights
license

Security & governance
SSO
SCIM
SOC 2
ISO 27001
data residency
retention controls
training-on-customer-data policy
admin controls

Availability
countries
languages
minimum age
regional restrictions

Popularity
company-reported user metric
reported value
metric definition
measurement period
external popularity signals

Evidence
field source
source type
verified date
verification confidence
historical versions
```

Schema.org already defines fields for software such as application category, supported countries and feature lists, and Google's software-application structured-data documentation supports price, ratings and category information. Using compatible semantics where practical would make the catalogue easier for search engines and machines to understand. citeturn541891search9turn917340search7

For models, Hugging Face's model-card pattern is also worth borrowing conceptually. Model cards contain metadata covering intended use, limitations, datasets, licenses and evaluation results, and Hugging Face uses metadata directly for discovery and filtering. citeturn541891search10

### Tags should describe capabilities, not marketing language

Do not allow every vendor to invent its own tags.

A vendor describing itself as an “AI-powered intelligent workflow productivity copilot” tells users almost nothing. Normalize claims into controlled concepts such as:

`text-generation`, `web-search`, `meeting-transcription`, `speech-to-speech`, `image-generation`, `video-generation`, `code-agent`, `RAG`, `browser-automation`, `workflow-automation`, `MCP-client`, `MCP-server`, `local-execution`, `API-access`, `self-hostable`.

Then maintain aliases:

`AI coding assistant → code-assistance`  
`AI programmer → code-assistance`  
`coding copilot → code-assistance`

The catalogue therefore becomes a lightweight ontology rather than a bag of keywords.

I would also separate **capabilities** from **use cases**.

“Text generation” is a capability.

“Draft sales email” is a use case.

“Sales” is a profession or department.

“Marketing automation” may be a workflow.

That distinction allows one product to participate in thousands of user queries without creating thousands of arbitrary categories.

## Constraint search, recommendations and trust

This is where The AI Catalogue can become substantially more useful than a traditional directory.

Imagine a user enters:

> “I need an AI coding assistant for a five-person startup. Maximum $100/month total. Must support VS Code and GitHub, cannot train on private code, and API access would be nice.”

The system should separate requirements into **hard constraints** and **preferences**.

Hard constraints might eliminate products immediately:

`team_cost ≤ $100/month`  
`VS Code = supported`  
`GitHub = supported`  
`customer_data_training = no`

Preferences could affect ordering:

`API available`  
`self-hosting available`  
`strong coding benchmark`  
`popular among developers`

That produces much better behavior than embedding the whole sentence and asking a language model which product “sounds closest.”

The architecture I would favor is:

**natural-language query → structured constraint extraction → deterministic filtering → evidence-aware scoring → generated explanation.**

The LLM should interpret the user's request, but factual eligibility should be determined by structured data whenever possible.

That gives you an extremely valuable answer format:

> **Recommended because:** supports VS Code and GitHub, fits your five-seat budget, and vendor documentation states that business data is not used for model training.  
>
> **Trade-off:** no self-hosted deployment.  
>
> **Pricing verified:** December 20, 2026.  
>
> **Confidence:** High.

This design also permits an important result that many recommendation systems avoid:

> **No product in the catalogue currently satisfies all of your constraints.**

That answer can be more useful than silently relaxing the user's requirements.

### Rankings should never be one mysterious score

Existing platforms illustrate why ranking provenance matters. Toolify explicitly exposes website-traffic-based rankings; Product Hunt says homepage points incorporate votes and other signals; Capterra's Shortlist combines recent user ratings and search interest; G2 combines satisfaction and market-presence inputs. citeturn231509search7turn231509search8turn231509search3turn231509search2

The AI Catalogue should therefore avoid claiming that something is simply the **“#1 AI tool.”**

Rankings should instead have explicit contexts:

**Most used**  
**Fastest growing**  
**Best fit for your constraints**  
**Most reviewed**  
**Lowest-cost qualifying option**  
**Most capable open-source option**  
**Most popular among developers**

For externally measured model usage, OpenRouter offers a useful precedent: it explains that its model ranking is based on tokens processed through its own API, explicitly says private activity is excluded, and cautions that higher usage does not demonstrate higher quality, lower latency or lower cost. citeturn541891search12

Artificial Analysis provides another useful model: its API performance methodology identifies workloads and reruns benchmarks repeatedly rather than presenting benchmark numbers without methodology. citeturn541891search11

A strong trust system for The AI Catalogue could display three separate states:

**Verified** — checked against a first-party source recently.  
**Reported** — supplied by the company but not independently reproduced.  
**Estimated** — calculated or sourced from a third party.

Every important field should eventually have provenance behind it.

Pricing should show:

**$20/month**  
*Source: vendor pricing page · checked 4 days ago*

rather than merely:

**$20/month**

Historical snapshots could become particularly valuable. A user considering a product could eventually see whether its entry plan moved from $20 to $30, whether the free tier disappeared, whether a model changed, or whether enterprise features moved between plans.

That historical dataset could become one of the catalogue's strongest long-term moats because competitors can copy today's price more easily than three years of verified changes.

## MVP and phased product direction

I would deliberately start **small and high-confidence**.

The first version does not need 20,000 products. In fact, beginning with thousands of low-quality entries risks making The AI Catalogue indistinguishable from existing directories.

I would launch with roughly **100–300 highly recognized products**, but make those records unusually complete.

The initial catalogue could intentionally represent several ecosystems:

OpenAI, Anthropic, Google Gemini, Microsoft Copilot, Perplexity, xAI/Grok, Meta AI, Midjourney, Adobe Firefly, Stable Diffusion ecosystems, ElevenLabs, Runway, Canva, Cursor, GitHub Copilot, Replit, Windsurf, Hugging Face, LangChain, LlamaIndex, PyTorch, TensorFlow, Vercel AI SDK, OpenRouter, Replicate, Together AI and major automation products.

That list is illustrative rather than a proposed final inclusion ranking.

The product development sequence I would favor is:

1. **Catalogue foundation.** Build canonical product pages, normalized categories, capability tags, official pricing, evidence links and “last verified” timestamps. Avoid reviews and complicated rankings initially.
2. **Comparison.** Allow two to five products to be compared across normalized characteristics such as pricing, platforms, capabilities, APIs, integrations and enterprise features.
3. **Constraint finder.** Add “What are you trying to do?” and translate natural-language requirements into structured filters.
4. **Personalized recommendation.** Allow preferences such as company size, budget, technical ability, region, operating system and existing stack to change rankings.
5. **Vendor portal.** Let companies claim profiles, propose corrections and supply private or difficult-to-find information—but never let payment overwrite independently maintained facts.
6. **Intelligence layer.** Add price history, release/change timelines, verified benchmarks where meaningful, market signals, alerts and an API/MCP interface.

MCP itself makes the final direction interesting. The protocol is now an open standard for allowing AI applications to discover and interact with external tools, resources and workflows, and its specification includes structured discovery of executable tools. citeturn541891search0turn541891search2

In other words, The AI Catalogue could ultimately be useful not only to **humans searching for AI tools**, but to **AI agents searching for tools**.

A future query could be:

> “Find me an accounting API that supports India, has an MCP server, costs less than $50/month and can create invoices.”

An agent could query the Catalogue's structured API and receive eligible services plus evidence.

That is a potentially stronger end-state than a website alone.

## Monetization, do's, don'ts and the durable advantage

The business model needs special care because monetization can directly undermine the thing that would make this product valuable: trust.

Sponsored placement is already common in the directory market. Toolify openly sells advertising and featured promotion, while Capterra explains that providers can pay for sponsored profiles but says payment does not influence its research methodology. citeturn634730search6turn231509search4

The appropriate model for The AI Catalogue is therefore **monetize access and visibility without selling the recommendation algorithm**.

Potential revenue streams include vendor profile subscriptions for analytics and richer company-managed content, clearly labeled sponsored placements, affiliate commissions, lead generation, premium buyer research, enterprise procurement functionality, dataset/API access, market-intelligence reports, and eventually change-monitoring subscriptions.

Affiliate links are entirely compatible with a trustworthy catalogue if they are disclosed properly. FTC guidance says material financial relationships should be clearly and conspicuously disclosed close to the recommendation or link rather than buried elsewhere. citeturn917340search0turn917340search1

My recommended operating principles are:

- **Do separate facts, vendor claims, estimates and editorial opinions.** Every important number should carry source, measurement definition and date.
- **Do preserve unknowns.** “Undisclosed” is better than an invented user count or misleading proxy.
- **Do show why something matched.** Recommendation explanations should expose the relevant constraints instead of presenting unexplained AI-generated rankings.
- **Do maintain one canonical entity per product.** Versions, plans, models, integrations and plugins should generally be connected records rather than duplicate listings.
- **Do make corrections easy.** Vendors should be able to submit evidence while the Catalogue preserves editorial control and revision history.
- **Do prioritize difficult-to-compare information.** Pricing limits, commercial licensing, privacy policy, API availability, integrations, deployment options, country availability and enterprise controls are more useful than another generic product description.
- **Don't sell ranking position inside organic results.** Sponsored products can appear, but they should occupy visibly sponsored inventory rather than quietly receiving ranking bonuses.
- **Don't create a universal “AI score.”** Quality depends on task, cost, latency, privacy, modality and user circumstances.
- **Don't call website visitors “users.”** Similarly, don't equate downloads, GitHub stars, API tokens, newsletter subscribers or enterprise customers.
- **Don't allow vendors to self-select arbitrary taxonomy.** They can suggest attributes, but normalization should remain controlled by the Catalogue.
- **Don't auto-generate thousands of thin SEO pages.** Google's current search guidance explicitly warns that generating many low-value pages primarily for rankings can constitute scaled-content abuse, regardless of whether AI or humans created them. citeturn917340search3turn917340search4
- **Don't optimize first for catalogue size.** The useful metric is closer to *percentage of user questions that can be answered confidently* than *number of listings*.

The most important strategic decision is therefore what **The AI Catalogue is actually cataloguing**.

If it catalogues *websites*, it is another directory.

If it catalogues **structured facts about AI products and the relationships between them**, it becomes something much more interesting: a product knowledge graph.

A conceptual relationship might eventually look like:

`Cursor → uses → AI models`  
`Cursor → integrates_with → VS Code ecosystem`  
`Claude → offered_by → Anthropic`  
`Claude → accessible_through → API`  
`Claude → supports → MCP`  
`MCP server → integrates_with → Notion`  
`Plan → belongs_to → product`  
`Plan → has_price → amount + currency + billing period`  
`Capability → supported_by → product`  
`Claim → supported_by → source`  
`Price → valid_during → date range`

That structure is the foundation for recommendations, comparisons, alerts, procurement workflows, APIs and eventually agent-to-agent discovery.

The durable competitive advantage is therefore unlikely to be the front-end catalogue itself. The moat would be **the continuously maintained dataset underneath it: normalized entities, verified facts, provenance, histories, relationships and user-fit signals**.

That also suggests a useful north-star metric for the company:

**How often can The AI Catalogue confidently identify the best-fitting set of options for a real user's constraints?**

That is a much stronger goal than becoming the site with the largest number of AI-tool pages.