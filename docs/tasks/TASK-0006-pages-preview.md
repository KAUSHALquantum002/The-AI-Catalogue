# TASK-0006 — GitHub Pages preview

Phase 0 · done · 2026-12-28 · Deployment verified

## Scope and inspection

The owner enabled Pages with GitHub Actions. Verify the public endpoint and prepare a static preview of the existing homepage. The [hosting decision](../decisions/0004-hosting-budget.md) covers this preview.

GitHub's public repository API reported public visibility and Pages enabled. The [project URL](https://kaushalquantum002.github.io/The-AI-Catalogue/) returned HTTP 404. Both the local tree and GitHub listed only application and documentation checks. The [application](https://github.com/KAUSHALquantum002/The-AI-Catalogue/actions/runs/52332380644) and [documentation](https://github.com/KAUSHALquantum002/The-AI-Catalogue/actions/runs/52332380543) runs passed on 9078522. The next commit, 696b123, triggered those same checks.

## Implementation and verification

The [workflow](../../.github/workflows/pages.yml) builds a single static file and deploys from main. Only the deployment job receives Pages and identity write permissions. The [build script](../../scripts/build-preview.sh) rejects Django template expressions to prevent publishing unrendered markup. It requires a new output directory and copies only the homepage. [GitHub workflow guidance](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages)

The shell syntax check and local build passed. The output contained only index.html. A Django test client returned HTTP 200 and identical bytes for /. Ruby parsed the workflow and confirmed both jobs and deployment permissions. Documentation links and whitespace checks passed.

After the push of 4b00996, the GitHub Actions API reported success for [Pages](https://github.com/KAUSHALquantum002/The-AI-Catalogue/actions/runs/52353849185), [application](https://github.com/KAUSHALquantum002/The-AI-Catalogue/actions/runs/52353849262) and [documentation](https://github.com/KAUSHALquantum002/The-AI-Catalogue/actions/runs/52353849334). A public curl GET returned HTTP 200 with the expected heading and text at the project URL. The local branch already tracked the deployed commit.

## Handoff

For later page changes, check the [Actions run](https://github.com/KAUSHALquantum002/The-AI-Catalogue/actions) and verify the public URL. To roll back, revert the affected source commit and rerun the workflow. To remove the preview, unpublish it through Pages settings.
