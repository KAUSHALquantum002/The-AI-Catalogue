# ADR-0010 — Product logos by domain

Accepted · 2026-12-30 · The project owner approved the 17 candidates in TASK-0018 and the production rollout after the local trial in TASK-0019.

## Scope

Keep the nine local marks in the [approved research set](../../templates/assets/research.json), including the two published products. Use remote images only for the 17 reviewed domains when the publishable key is configured. Keep the default preview offline and preserve the [approved layout](0006-design.md).

## Provider choice

Recommend Logo.dev for its explicit missing-image response and hard free limit. The [free plan](https://www.logo.dev/pricing) includes 500,000 CDN requests per month. Personal projects are exempt from attribution. Recheck the terms before commercial use. Use the [domain image endpoint](https://www.logo.dev/docs/use-cases/logo-from-domain) with a publishable key, a 128px image and `fallback=404`. Leave paid usage disabled.

[Brandfetch](https://brandfetch.com/developers/logo-api) offers one million monthly requests under fair use with no attribution requirement. Its free service requires direct image links. The [typed domain URL](https://docs.brandfetch.com/logo-api/overview) uses `https://cdn.brandfetch.io/domain/example.com?c=CLIENT_ID`. Revisit this option if traffic approaches the Logo.dev limit.

## Preview rules

Use the validated HTTPS official URL. Extract the hostname and remove a leading `www.` only. Send the domain alone with the public image key. Exclude paths, queries, source links and search text. A browser request exposes the visitor's IP address to the provider. Review that trade-off before any public rollout.

Use the same image on the card and detail view. Preserve the existing 44px display size and empty alt text beside the product name. Load images lazily. On a missing image, timeout or quota error, hide the image and keep the product name visible. Use the existing name-only treatment for unverified brands.

## Verification and rollback

Check each returned mark against the official site before accepting it. Test the offline default, missing keys, shared hosts, blocked requests and failed images in both views. Disable the opt-in setting to return to local assets. No migration is needed. See the [domain audit](../tasks/TASK-0018-logo-review.md).
