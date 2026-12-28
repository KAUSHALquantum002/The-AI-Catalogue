# ADR-0003 — Editor access

Proposed · 2026-12-28 · Project owner approval pending

## Decision requested

Use invite-only Django accounts and server-side sessions. Grant draft editing and publishing separately through groups. Require explicit permission for each transition and a different reviewer for publication. Record reviewer identity and reason. Public access is anonymous. [Django permissions](https://docs.djangoproject.com/en/5.2/topics/auth/default/)

## Trade-offs and verification

Local accounts require secure recovery, revocation and a second reviewer. An external identity provider could centralize access if the team already operates one. Confirm staffing and decide on multifactor authentication and retention before enabling editor access. Test anonymous requests, missing permissions, self-approval, CSRF and revoked accounts. Disable editorial routes and invalidate sessions during rollback while retaining revision history. Revisit if staffing or identity requirements change.
