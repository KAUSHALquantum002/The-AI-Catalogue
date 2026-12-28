# UI/UX design consistency

Status: proposed baseline v0.1 | 2026-12-28

## 1. Experience principles
The product is a neutral, research-oriented discovery and comparison interface. Optimize for scanning, filtering, comparing and understanding evidence. Aesthetic direction: restrained, legible, information-rich, with progressive disclosure rather than decorative gradients, excessive cards or motion. Users should be able to browse and compare without registration. Do not use dark patterns, artificial scarcity, misleading verification badges or paid ranking disguised as relevance.

## 2. Design system
Use a shared token source and reusable primitives. The following are proposed starting values, not final brand approval. Define semantic tokens for both themes if dark mode is implemented; do not just invert colors. Validate contrast before adoption.

| Token | Proposed light value / rule |
|---|---|
| canvas / surface | #F8FAFC / #FFFFFF |
| text / muted | #0F172A / #475569 |
| border | #CBD5E1; use stronger borders where needed for controls |
| primary / on-primary | #1D4ED8 / #FFFFFF |
| success / warning / danger | #166534 / #92400E / #B91C1C |
| focus | #2563EB, 2px visible outline with offset |
| typography | System sans-serif initially; 14px secondary, 16px body, 20px section, 28–32px page heading |
| spacing | 4, 8, 12, 16, 24, 32, 48, 64px |
| radius | 6px controls, 10px cards, 12px dialogs |
| shadows | Subtle elevation only for overlays and necessary hierarchy |
| motion | 120–200ms for functional transitions; respect reduced-motion preference |
| layout | Max content width about 1440px; fluid gutters 16–32px |

Use semantic token names in components; do not scatter raw colors, arbitrary font sizes or one-off spacing. Use one icon family, recognizable labels and consistent icon size. Product logos retain their own colors; do not color-code nationalities or imply quality via flags. Brand identity and final font require approval.

## 3. Information architecture and page contracts
Suggested public routes (adapt to approved router): `/`, `/tools`, `/tools/:slug`, `/categories/:slug`, `/compare`, `/methodology`. Later `/workflows`, `/creations/:slug`, and vendor/creator areas. Private editorial routes require authorization. Use stable URLs and descriptive page titles; support browser back/forward.

### Home
Clear statement of purpose, prominent task/product search, common categories and curated entry points. Explain why users should trust the data. No autoplay, oversized promotional hero or unverified popularity claims. Avoid requiring onboarding before search.

### Browse and search
Desktop: filter rail, result count, sort control and grid/list of consistent records. Mobile: single-column results with labeled filter button and accessible drawer; show applied filter chips and clear-all. Keep filter state in URL, preserve scroll/focus where appropriate, and show deterministic sorting and pagination. Separate hard requirements from preferences once supported. Offer exact matches and clearly separated possible matches with unknown requirements. Provide no-match recovery without silently changing filters.

### Product card
Order: product identity/logo, entity type, one-line purpose, verified starting price with units/commitment, limited capability tags, origin text when known, last checked indicator, compare action. Avoid presenting unavailable metrics as zero. Use consistent card dimensions without hiding critical qualifiers; truncate secondary descriptions only, with accessible full detail. A card's official-link and compare controls must be independently operable.

### Product detail
Identity and official link; overview; capabilities; plans and billing terms; platforms/integrations; origin/organization; adoption metrics; evidence and update history; alternatives when available. Use consistent section order and anchor navigation for long records. Plan-specific facts stay associated with the selected plan; do not imply enterprise features exist on a free plan. Separate origin, headquarters and data hosting. Show original units and source dates alongside estimates.

### Comparison
Compare 2–4 products in MVP; align like-for-like fields, preserve plan context and keep headers visible when practical. Clearly mark differences, not applicable, unknown and non-comparable values. On narrow screens allow a labeled, keyboard-accessible scrollable comparison region or field-by-field stacked layout; don't force page-wide horizontal scrolling. Provide remove/replace actions and a shareable selection URL. Do not hide uncertainty to make a winner appear.

### Editorial workspace
Use explicit draft/published state, validation errors beside fields, source/verification date inputs, change preview and confirmation for publication/archive. Show audit history and prevent accidental loss of unsaved changes. Do not expose private submissions to the public.

### Future creation preview
Preview media with permission and attribution, creator name, original link, sponsorship disclosure and tools used below (each linked to canonical catalogue record). Include role/order, version/plan if known and self-reported vs checked labels. No autoplay audio. Video needs captions or equivalent text where feasible; images need meaningful alt text. Keep creator features out of MVP navigation until usable.

## 4. Shared component inventory
Build and document reusable Button, Link, Input, Select, Checkbox, FilterChip, SearchField, ProductCard, ProductLogo, CapabilityTag, PriceDisplay, EvidenceLink, StatusLabel, ComparisonTable, EmptyState, ErrorState, Skeleton, Dialog, Drawer, Pagination and Toast. Add variants only when needed. Define props, keyboard behavior, responsive behavior, state examples and token usage. Prefer native semantic elements over custom controls. Buttons perform actions; links navigate. Do not nest conflicting interactive controls.

## 5. Data presentation language

| Meaning | Display example |
|---|---|
| First-party source checked | Source checked · 28 Dec 2026 |
| Company statement | Company-reported · metric and period |
| Third-party estimate | Estimated · methodology/source |
| No public figure | Undisclosed (only when appropriate) |
| Evidence missing | Not verified |
| Feature explicitly absent | Not supported |
| Outside scope | Not applicable |
| Past review deadline | Needs re-verification · last checked date |
| Commercial relationship | Sponsored / Affiliate link |

Dates above are format examples, not actual product facts. Do not use a generic green checkmark to imply all facts about a vendor are verified. Use evidence links near material claims; show status text as well as color. Price examples must include unit: `USD 20/month, billed annually` is different from monthly billing; show total commitment where relevant. No invented user count, rating, testimonial or source. Keep terminology identical across card, detail and comparison.

## 6. Responsive and accessible interaction
Target WCAG 2.2 AA as a proposed project quality standard, not a claim of conformance. Use meaningful page landmarks, heading hierarchy, labels, descriptive link names, text contrast at least 4.5:1 for normal text and 3:1 for large text; ensure relevant non-text contrast. Aim for 44px touch targets. Support keyboard navigation, visible focus, dialog focus management and escape, screen reader status announcements, error association and reduced motion. Do not rely on hover or color alone. Ensure zoom/reflow and no clipping of long names or translations.

Design mobile-first; suggested breakpoints 640, 768, 1024 and 1280px, adjusted for content needs. Check 320, 390, 768, 1024 and 1440px widths and 200% zoom. Prefer fluid layouts and responsive images. Test with real long labels and missing logos.

## 7. State and feedback matrix
Every data-dependent view must cover initial, loading, success, empty, partial/unknown, stale, error and recovery states. Keep loading skeleton geometry stable; distinguish no records from failed requests. Preserve filter selections on failure and offer retry. Use inline feedback for field errors; reserve toasts for transient confirmations, not essential information. Never show a success state before persistence succeeds.

## 8. UI change review
For each change record routes/components affected, design tokens used, screenshots at mobile and desktop, keyboard/focus checks, contrast checks, empty/loading/error states, real data edge cases and known limitations. Compare against existing component patterns. If introducing a new visual pattern or changing a global token, document alternatives and obtain approval before applying across the site. No unreviewed redesign while implementing a bug fix.
