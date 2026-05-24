# Frontend Testing And Release Plan

Last updated: 2026-05-23

## Purpose

Define test layers and release gates for frontend milestones so quality checks are predictable before merges and releases.

## Test Layers

## 1. Unit Tests

Coverage focus:

- Auth state transitions and token utility logic.
- Route guard decisions and fallback rendering.
- Shared utility behavior (error mapping, env parsing).

Expected command:

- `test` script from frontend package manager configuration.

## 2. Integration Tests

Coverage focus:

- Login, refresh, and logout interaction flows.
- Protected-route redirect behavior.
- API client error handling for auth and network failures.

Expected command:

- `test:integration` (or equivalent) once defined.

## 3. Smoke Tests

Coverage focus:

- App boots locally without runtime errors.
- Critical routes render (`/`, `/login`, protected route, not-found route).
- Production build succeeds.

Expected commands:

- `dev`
- `build`

## Quality Gates

## Pull Request Gate

- Lint passes.
- Unit tests pass.
- Build passes.
- No unresolved TODO markers in auth/routing critical paths.

## Pre-Release Gate

- Integration tests pass.
- Smoke checks are validated against current backend auth endpoints.
- Environment variable documentation is current.

## Test Data And Environments

- Local backend target: `http://localhost:8000` by default.
- Use non-production test credentials.
- Do not store secrets in committed frontend env files.

## Defect Triage Workflow

1. Classify issue as blocker, major, or minor.
2. Block release for unresolved blocker issues.
3. Capture reproduction steps and linked failing test case.
4. Add remediation task to frontend implementation checklist.

## Exit Criteria

- Unit, integration, and smoke suites pass on latest branch.
- Known issues list contains no blockers.
- Frontend checklist Milestone 6 validation items are complete.

## Cross-Links

- Frontend implementation checklist: [./frontend-implementation-checklist.md](./frontend-implementation-checklist.md)
- Frontend Milestone 3 auth API spec: [./frontend-milestone-3-auth-api-spec.md](./frontend-milestone-3-auth-api-spec.md)
- Backend API reference: [../../backend/api-reference.md](../../backend/api-reference.md)
