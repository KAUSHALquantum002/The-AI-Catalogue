# TASK-0011 — Launch the empty catalogue

Phase 1 · done · Codex · 2026-12-30

Implement [ADR-0008](../decisions/0008-vercel-neon.md). Check the current local branch, hosted credentials and deployment entry point. The existing Pages workflow publishes a static research preview. The local Django app has a price editor and PostgreSQL migrations. Preserve the existing staged and unstaged work.

Verify the WSGI application, database settings, empty and error states, published-only reads, editor isolation and CI. Confirm live HTTPS and a successful database query before adding real records.

## Implementation and checks

Added the WSGI entry point, Python 3.14 runtime manifest, Singapore function region, template packaging, exact host checks and verified TLS for Neon. Hosted URLs exclude the editor. Removed the Pages deployment workflow locally and kept the research examples as a separate local preview.

The homepage uses the existing single-column base template and native links. It shows up to 30 published plans, an empty message or an HTTP 503 retry link. Drafts stay private. No data was imported.

- The first local PostgreSQL run was blocked by shared memory permissions. The authorized retry applied migrations, passed `migrate --check` and ran `sh scripts/check.sh` successfully. All 17 tests passed, including hosted host checks, secure cookies, editor isolation and empty versus failed database reads. Ruff, mypy, Django, compilation, package and documentation checks passed.
- Installed the five pinned runtime packages in a fresh virtual environment after a network restriction. Django checks and WSGI template loading passed with synthetic connection settings. This did not contact Neon.
- The initial narrow Chrome image cropped the text. A fixed-width frame confirmed correct wrapping at [320px](../design/TASK-0011-home-320-empty.png). The [desktop capture](../design/TASK-0011-home-1440-empty.png) also fits. Full keyboard traversal, zoom and contrast checks remain open.

## Blocker and handoff

No authenticated Vercel or Neon session was available. The owner needs to authorize access to the free projects. Then follow the [runbook](../runbooks/vercel-neon.md) to apply the initial schema, deploy and check the public URL. Hosted CI, actual Neon connectivity and deployment remain unverified. Existing changes were staged before this task. The new changes are local and the Git index was preserved.

2026-12-30 — The owner reported creating the Neon resource AI-Cat. The next step is to confirm the Vercel project connection and the two database variable names. The workspace still lacks authenticated provider access. The initial migration and live checks remain pending.

2026-12-30 — The owner confirmed the Vercel connection. The exact Vercel project URL and environment variables remain unverified. Added a local first-run helper with hidden input, direct URL validation, an empty database check and explicit confirmation. See the [runbook](../runbooks/vercel-neon.md).

Shell syntax and noninteractive refusal passed. Rehearsed the helper's Python body using simulated prompts and a disposable local PostgreSQL database. Invalid and pooled URLs stopped early. Cancellation left the database empty. The confirmed run applied all migrations and reported zero revisions. A second run refused the populated schema. The full 17-test suite passed after retrying with shared memory access. Live migration requires the owner to enter the direct URL locally.

## Credential incident · 2026-12-30

A database credential was shared in chat. Treat it as exposed. The credential was neither used nor written to the repository. A local filename-only scan found no matching Neon password patterns. Account access is unavailable here. The owner must [reset the role password](https://neon.com/docs/manage/roles), refresh the Vercel connection variables and use the replacement direct URL only at the hidden local prompt. Rotation, access review and live migration remain unverified.

## TLS failure and fix · 2026-12-30

The owner's first migration attempt failed during the table check, before any schema writes. OpenSSL verified the Neon hostname using both local CA bundles. A password-free psycopg probe reproduced the failure with system roots and reached the password request with either explicit bundle. The bundled OpenSSL default points to a different CA location.

The macOS client now uses /etc/ssl/cert.pem. Linux retains system roots. Both require full certificate and hostname verification and channel binding. The helper now reports a concise connection error. The authorized local PostgreSQL retry passed all 18 tests and the simulated TLS error check. No authenticated Neon query ran. The owner must retry with the rotated URL.

## Migration and deployment handoff · 2026-12-30

The owner reported completing the migration after the script displayed the plan. The final row count and password rotation remain unverified. A read-only GitHub ref check showed main at 5758be2. The deployment files are still local. No Vercel session or confirmed public URL was available.

An untracked local environment file contained a credential. Added it to the Git and Vercel exclusion lists and kept the file private. Confirm the replacement credentials and production settings before publishing. Verify the empty homepage and disabled editor using the [runbook](../runbooks/vercel-neon.md).

## Domain check · 2026-12-30

The owner supplied the [public domain](https://aicatneon.vercel.app/) and [Vercel project settings](https://vercel.com/kaushalquantum002s-projects/ai_cat_neon/settings/domains). Public HTTPS requests for / and /editor/login/ both returned HTTP 404 with Vercel's DEPLOYMENT_NOT_FOUND. This prevents verification of the Django routes. GitHub main remains at 5758be2. Confirm the linked repository, production branch and rotated credentials before deploying the local changes. [Vercel error reference](https://vercel.com/docs/errors/deployment_not_found)

2026-12-30 — The owner confirmed the GitHub repository connection. A fresh homepage request still returned 404 DEPLOYMENT_NOT_FOUND. The local deployment remains uncommitted. Check production branch tracking under Settings → Environments → Production and confirm the rotated Neon variables before publishing. [Vercel branch settings](https://vercel.com/docs/git)

## Deployment checks · 2026-12-30

The owner confirmed main as the production branch, password rotation and both refreshed Neon variables. GitHub main matched local HEAD at 5758be2. The preflight check confirmed the local credential file was ignored and untracked. The local cluster required an authorized retry for shared memory. Migrations applied, the migration drift check found no changes, and all 18 tests and configured checks passed. The empty homepage returned HTTP 200 locally.

## Production attempt

Pushed 340b4c5 to main. GitHub reported success for [application](https://github.com/KAUSHALquantum002/The-AI-Catalogue/actions/runs/52709036697) and [documentation](https://github.com/KAUSHALquantum002/The-AI-Catalogue/actions/runs/52709036804). The [Vercel production deployment](https://vercel.com/kaushalquantum002s-projects/ai_cat_neon/BerXdPkCF9N8qhhM2NqwedxmU9sA) failed. The domain still returned HTTP 404 DEPLOYMENT_NOT_FOUND during the rollout. Vercel's deployment API required authentication. The public GitHub status provided no underlying error.

The owner can share the first redacted error from Build Logs. Check the production variable names and Django preset against the [runbook](../runbooks/vercel-neon.md). Live Neon reads and the hosted editor restriction remain unverified.

## Domain follow-up

The owner confirmed the domain is configured and shows No Deployment. A fresh check returned HTTP 404. GitHub still lists the failed production deployment for 340b4c5 as the latest attempt. The Vercel events endpoint denied unauthenticated access. The owner can open the failed deployment in the Deployments tab and share the first error in Build Logs or Deploy Logs with credentials removed. [Vercel log access](https://vercel.com/docs/deployments/logs)

## Python build retry · 2026-12-30

The owner supplied the build error. Vercel reported DJANGO_SETTINGS_FAILED because its settings check could not import django.core.management. The builder runs this check after dependency installation. Moved the five runtime pins from requirements.txt to the project metadata in pyproject.toml and declared catalogue.wsgi:application explicitly. The hosting test now loads that entrypoint. The original install log is unavailable. [Vercel Python builder](https://github.com/vercel/vercel/blob/main/packages/python/src/index.ts)

Extracted the manifest pins and verified them against requirements.lock. A fresh Python 3.14.4 environment passed pip check, Django checks and five hosting tests using synthetic settings. The authorized local PostgreSQL retry passed all 18 tests, migration drift, lint, formatting, type and documentation checks. The empty homepage returned HTTP 200. Production verification remains pending.

Pushed 03d3166 to main. GitHub passed [application](https://github.com/KAUSHALquantum002/The-AI-Catalogue/actions/runs/52710176626) and [documentation](https://github.com/KAUSHALquantum002/The-AI-Catalogue/actions/runs/52710176648). The [production retry](https://vercel.com/kaushalquantum002s-projects/ai_cat_neon/7RFLwXgfWMzxSty6gKARaJ1XU9gh) failed. Both public routes returned HTTP 404 DEPLOYMENT_NOT_FOUND. The events API returned HTTP 403 because authentication was unavailable. The cause of this attempt is unknown. Request the redacted install output and first error from this deployment before changing the configuration again.

## Production key · 2026-12-30

The owner's 03d3166 traceback confirms Django loaded on Python 3.14.10. The settings import stopped at catalogue/settings.py line 9 because DJANGO_SECRET_KEY was absent. Local import reproduced the same KeyError. A temporary 64-character key and synthetic hosted settings passed the import, Django checks and all five hosting tests. No live database query ran.

The owner must configure the production secret and redeploy 03d3166 using the [runbook](../runbooks/vercel-neon.md). No authenticated Vercel session is available here. The application still requires a strong key. Live homepage and editor checks remain pending.

## Live database read · 2026-12-30

GitHub reported a [successful Vercel deployment](https://vercel.com/kaushalquantum002s-projects/ai_cat_neon/CkwQQjfoVXBnogVdsP17aUd4x2vQ) for 03d3166. Two public HTTPS requests returned the Django HTTP 503 retry page. The editor login returned Django HTTP 404. The homepage caught a database exception while loading published prices. The cause remains unknown.

Added a fixed reason label to the server log for failed catalogue reads. No raw driver text appears in the response or diagnostic. With hosted settings, simulated schema, authentication, TLS and unknown failures emitted the expected labels and returned HTTP 503. The authorized PostgreSQL retry passed all 18 tests, including redaction, and the configured checks. No migration drift was detected. The empty homepage returned HTTP 200 locally. Production verification requires the [runtime log](../runbooks/vercel-neon.md).

Pushed 5cf2173. Both [application](https://github.com/KAUSHALquantum002/The-AI-Catalogue/actions/runs/52712113321) and [documentation](https://github.com/KAUSHALquantum002/The-AI-Catalogue/actions/runs/52712113364) passed. Vercel [deployed successfully](https://vercel.com/kaushalquantum002s-projects/ai_cat_neon/9Y3fEXhyeX9AkeUK3pLF6vtwctnN). The homepage returned HTTP 503 again from sin1 and editor login returned HTTP 404. The events API requires authentication. The owner can share only the catalogue_read_failed reason from the runtime log for the new request.

## Linux TLS verification · 2026-12-30

The owner supplied seven runtime entries with reason=tls. The bundled driver can use a different OpenSSL trust path from the operating system. Linux now selects a standard CA file explicitly when available and retains full hostname verification and required channel binding. The exact production trust path is unknown.

An authorized password-free probe of the pooled Neon endpoint used the Linux selection logic on macOS. The driver verified TLS and reached the password request without authenticating or querying data. The authorized temporary PostgreSQL run passed all 19 tests, including Linux trust path selection, plus the configured checks and migration drift check. The local empty homepage returned HTTP 200. The production read remains to be verified.

Pushed f34ed3a. The [Vercel deployment](https://vercel.com/kaushalquantum002s-projects/ai_cat_neon/FqvxF1Fj2WAwch8pGZDALZMdnkwy) was pending during the first check. The homepage returned HTTP 503 and editor login returned HTTP 404 during rollout. GitHub Actions had started. Permission for a second network check was declined. The final deployment, CI and live database read remain unverified.

## Owner verification · 2026-12-30

The owner reported “No plans have been published yet” on the [production homepage](https://aicatneon.vercel.app/). The [view](../../catalogue/views.py) evaluates the published price query before rendering the [template](../../templates/home.html). This message confirms a successful read with zero published results. Database failures use the separate HTTP 503 retry page.

The owner supplied the page text. Final HTTP headers, deployed revision, CI results and the editor response after rollout remain unchecked. No further network checks ran. Before publishing records, confirm hosted recovery, retention and owner access under the [launch runbook](../runbooks/vercel-neon.md).

## Launch verification · 2026-12-30

The follow-up HTTPS check returned HTTP 200 and the empty message at /, and Django HTTP 404 at /editor/login/. GitHub reported the [Vercel deployment](https://vercel.com/kaushalquantum002s-projects/ai_cat_neon/FqvxF1Fj2WAwch8pGZDALZMdnkwy) successful for f34ed3a. Both [application](https://github.com/KAUSHALquantum002/The-AI-Catalogue/actions/runs/52712704376) and [documentation](https://github.com/KAUSHALquantum002/The-AI-Catalogue/actions/runs/52712704429) workflows passed. This closes the read-only launch. The [first price review](TASK-0012-first-prices.md) covers the next step.
