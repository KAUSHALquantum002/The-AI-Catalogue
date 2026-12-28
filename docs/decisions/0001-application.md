# ADR-0001 — Application

Accepted · 2026-12-28 · Project owner approved Django 5.2 and Python 3.14 for Phase 0 in this session.

## Decision

Use a single Django 5.2 application with Python 3.14, server-rendered templates and progressive enhancement. Select a supported patch at implementation and lock reviewed dependencies. Python 3.14 support starts with Django 5.2.8. [Compatibility](https://docs.djangoproject.com/en/5.2/faq/install/)

## Rationale and trade-offs

Public pages and editorial forms share validation and publication rules. Keep views and templates in presentation, use cases in application services, eligibility and pricing in typed domain functions, and ORM access in persistence adapters. A separate browser application and API would require two build pipelines and duplicated contracts. Server rendering requires careful focus and state handling for interactive comparison.

## Validation and rollback

After approval, verify a clean setup, a minimal page, a smoke test, formatting, linting, type checks and CI. Revisit if interaction testing exposes limitations. Revert the scaffold before data import if validation fails. Review [storage](0002-storage-search.md) and [access](0003-editor-access.md) separately.
