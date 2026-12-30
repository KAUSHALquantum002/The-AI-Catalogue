# Vercel and Neon launch

Phase 1 · [Hosting decision](../decisions/0008-vercel-neon.md) · 2026-12-30

## First deployment

For the [approved logo rollout](../decisions/0010-logo-delivery.md), set `LOGO_DEV_PUBLISHABLE_KEY` in the Vercel Production environment only. Use the public `pk_` value and redeploy. Never use a secret key. Verify that 17 distinct logo domains appear in the page and that the guide explains the external requests. Remove the setting and redeploy to disable them.

1. Use a personal Vercel Hobby project and a new Neon Free database. Confirm the free tier in both dashboards. The app uses Singapore (`sin1`). Choose Singapore for Neon to keep database requests local to the function. [Vercel regions](https://vercel.com/docs/regions) · [Neon regions](https://neon.com/docs/introduction/regions)
2. Import the reviewed GitHub branch through Vercel with the Django preset and repository root. Enable Vercel system variables. Set a unique random `DJANGO_SECRET_KEY` of at least 50 characters as a sensitive server-side variable. Use a separate value per environment. [Django](https://vercel.com/docs/frameworks/full-stack/django) · [System variables](https://vercel.com/docs/environment-variables/system-environment-variables)
3. Connect Neon via the Vercel Marketplace using password credentials. Use the default variable names. The application expects a pooled `DATABASE_URL` and verifies the server certificate. Scope production credentials to production. Give previews a separate database branch or leave previews disabled. [Neon integration](https://neon.com/docs/guides/vercel-managed-integration)
4. Apply the initial schema once from a trusted local terminal. Open Vercel Storage → AI-Cat → Open in Neon → Connect. Choose the production branch, turn off connection pooling, and copy the raw PostgreSQL URL. Run the helper from the project root with the [local virtual environment](../../README.md) installed. [Direct connections](https://neon.com/docs/connect/connect-from-any-app)

```sh
sh scripts/initialize-neon.sh
```

Paste the unpooled URL at the hidden prompt. Check the endpoint and database against Neon, then type `migrate` to apply the plan. The helper stops if it finds existing tables. It uses a temporary key for the management process. Keep the Vercel key stable. A deployment build never runs migrations.

Keep the default install command. Vercel uses the runtime dependencies and WSGI entrypoint in `pyproject.toml`. Keep the five runtime pins aligned with `requirements.lock` for local development. If the settings check cannot import Django, verify the build root and the dependency installation log. [Python runtime](https://vercel.com/docs/functions/runtimes/python)

On macOS the bundled driver uses `/etc/ssl/cert.pem` explicitly. Linux checks the standard OS CA bundle files under `/etc/pki` and `/etc/ssl`, then Python's default CA file and finally libpq's system roots. Keep `verify-full` and channel binding enabled. A certificate failure during the table check occurs before migrations. [Neon TLS guidance](https://neon.com/docs/connect/connect-securely) · [Python trust paths](https://docs.python.org/3/library/ssl.html#ssl.get_default_verify_paths)

5. Deploy the reviewed commit and verify HTTPS at the actual deployment URL. Expect HTTP 200 and “No plans have been published yet.” This confirms the database query ran. A database error returns HTTP 503 with a retry link. Check that /editor/login/ returns 404. Confirm the target and review the deployment logs without exposing secrets.

## First publication

The [first publication](../tasks/TASK-0012-first-prices.md) completed on 30 Dec 2026. This procedure applies only to an empty catalogue. Use the project owner's local terminal with the [virtual environment](../../README.md) installed. Confirm access to AI-Cat and its production branch. Check the project's restore history before writing. Neon Free lists a six-hour history window with a 1 GB change limit. Check the actual project setting and note the time before publication. [Neon history window](https://neon.com/docs/postgres/backup-restore/history-window)

From the repository root run this once.

```sh
.venv/bin/python -m scripts.publish_first_prices
```

1. Paste the current direct Neon URL at the hidden prompt with pooling off. Check the displayed host and database against the production branch. Type `AI-Cat` after confirming the target and recovery settings.
2. For a new account, choose a unique catalogue password with at least 12 characters and enter it twice. The command explains any password rejection and prompts again. For an existing account, enter the owner password once. Review both amounts, units, source links and observation dates. Type `publish` to commit both prices. Any other response cancels the transaction.
3. Check the [homepage](https://aicatneon.vercel.app/) and both plan links. Expect USD 19 per granted seat per month and USD 0.017 per minute of live audio. Verify the sources and the 404 response at /editor/login/. If the connection drops during commit, check the live records before retrying. The command stops on an existing catalogue.

## Recovery

For HTTP 503, reload the [homepage](https://aicatneon.vercel.app/) and open the [project runtime logs](https://vercel.com/kaushalquantum002s-projects/ai_cat_neon/logs). Filter for the latest production request to / and search for `catalogue_read_failed`. The application records only a fixed reason label. [Runtime logs](https://vercel.com/docs/logs/runtime)

- For `authentication`, check the production Neon integration and refresh the pooled credentials. For `database_name`, `schema` or `permissions`, verify the branch, database and role against the migration target before any writes.
- For `tls` or `channel_binding`, check the runtime trust bundle and Neon connection settings. Preserve certificate verification and channel binding. For `timeout` or `unknown`, check the Neon compute status and request timing.

If the build reports `KeyError: 'DJANGO_SECRET_KEY'`, check the exact name and Production scope in [project environment variables](https://vercel.com/kaushalquantum002s-projects/ai_cat_neon/settings/environment-variables). If the key is missing, generate it on macOS and copy it directly to the clipboard.

```sh
python3 -c 'import secrets; print(secrets.token_urlsafe(48), end="")' | pbcopy
```

Paste the value into Vercel as a Secret for Production only. Save it, clear the clipboard and redeploy the same commit from Deployments. A saved variable applies to new deployments. Verify the homepage and editor route in step 5. [Secret variables](https://vercel.com/docs/environment-variables/sensitive-environment-variables) · [Deployment scope](https://vercel.com/docs/environment-variables)

For a failed deployment, restore the previous compatible Vercel build or pause the first launch. Preserve the database. For recovery of editorial records follow the [recovery runbook](history-recovery.md). Before population, confirm retention, recovery and the owner access plan. Retire the old Pages site through GitHub settings after verifying the replacement.
