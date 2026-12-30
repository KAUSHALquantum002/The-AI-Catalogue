# ADR-0003 — Solo editor access

Accepted · 2026-12-29 · Project owner approved the solo editor workflow in this session.

## Decision

Use one privately provisioned Django account for the owner. Public browsing stays anonymous. Use database-backed sessions and grant the owner explicit permissions to edit, review, publish and archive. Check each permission on the server. Protect mutations with CSRF checks. [Django permissions](https://docs.djangoproject.com/en/5.2/topics/auth/default/) · [Sessions](https://docs.djangoproject.com/en/5.2/topics/http/sessions/) · [CSRF](https://docs.djangoproject.com/en/5.2/howto/csrf/)

## Review workflow

The owner performs both editing and review. A saved draft stays private. During review, inspect the proposed changes against the original sources, confirm the scope and dates, and record the reason for the decision. Label this as owner review in the audit history. Keep unresolved conflicts in review and mark missing evidence as unknown.

Publishing requires a separate confirmation of the reviewed revision. Editing it again returns it to draft. An approved publication updates the public record and its evidence in one transaction. A rejected revision leaves the previous publication available. Preserve the owner identity, timestamps and decision history under [ADR-0005](0005-catalogue-contract.md).

## Trade-offs and verification

Solo review leaves factual mistakes easier to miss. A distinct review step lets the owner compare the draft with the source before publishing. Confirm recovery, multifactor authentication and retention before enabling editor access.

Test that the owner can publish a reviewed revision and that direct publication from draft, publication after a new edit, anonymous writes, revoked sessions and requests without CSRF protection fail. Verify that a failed publication preserves the previous version. Disable editorial access and invalidate sessions during rollback while retaining history.

Revisit this design if a second editor joins. The independent approval requirement for vendor claims in [Phase 5](../DEVELOPMENT_PHASES.md) still applies.
