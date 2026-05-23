# Current State

Last updated: 2026-05-23

## Project Summary

SBMA is an early-stage Django-first application intended to become a full small business management platform with a future React frontend.

## Repository Shape

- `backend/` contains the active application code.
- `frontend/` exists but is currently empty.
- `docs/` includes planning folders and documentation.

## Backend Snapshot

- Framework: Django 6
- API style: Django REST Framework + JWT authentication
- Auth: SimpleJWT with refresh token rotation and blacklisting
- Health checks: Protected by a static secret header and IP allowlist
- Database support: SQLite and PostgreSQL via `DATABASE_URL`
- Tooling: uv, pytest, black, bandit

## Frontend Snapshot

- `frontend/` is present but has no scaffolded code yet.
- Current backend config already anticipates frontend origin usage (`CORS_ALLOWED_ORIGINS`).

## Tests Snapshot

`backend/tests/` currently contains placeholder folder structure:

- `unit/`
- `integration/`
- `smoke/`
- `fixtures/`

## Known Gaps

- No frontend implementation yet.
- Minimal backend domain modules beyond config/auth/health setup.
- Test directories are mostly placeholders and need test cases.
- CI/CD and production deployment process are not yet documented in repository automation files.
