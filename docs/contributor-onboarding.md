# Contributor Onboarding

Last updated: 2026-05-23

## Purpose

This page is the single starting point for contributors working on SBMA.

## 1. Understand The Current Project

- Read project state: [project/current-state.md](project/current-state.md)
- Read architecture: [architecture/system-overview.md](architecture/system-overview.md)
- Read backend architecture details: [architecture/backend-architecture.md](architecture/backend-architecture.md)

## 2. Set Up Local Backend

Follow complete setup and run steps:

- [backend/setup-and-run.md](backend/setup-and-run.md)
- [backend/configuration.md](backend/configuration.md)

Quick command sequence:

```powershell
cd backend
copy .env.example .env
uv sync
uv run python manage.py migrate
uv run django runserver 0.0.0.0:8000
```

## 3. Verify Core Endpoints

- API reference: [backend/api-reference.md](backend/api-reference.md)
- Health checks: [operations/health-checks.md](operations/health-checks.md)

## 4. Security Basics Before Coding

- Secret handling and rotation: [operations/security-and-secrets.md](operations/security-and-secrets.md)
- Avoid committing sensitive values in `.env`.

## 5. Testing Expectations

- Test strategy and commands: [backend/testing.md](backend/testing.md)

Minimum expectation for meaningful backend changes:

- Add or update tests in unit, integration, or smoke scope.
- Run test suite locally before submitting changes.

## 6. Frontend Contribution Path

Frontend is currently not scaffolded. Use:

- Frontend status: [frontend/README.md](frontend/README.md)
- Frontend milestone checklist: [planning/frontend/frontend-implementation-checklist.md](planning/frontend/frontend-implementation-checklist.md)

## 7. Planning And Documentation Standards

- Active planning docs: [planning/README.md](planning/README.md)
- Documentation templates: [templates/README.md](templates/README.md)

When adding a feature:

1. Create a feature spec from template.
2. Update planning checklist or add a new plan.
3. Document API and operations impact if applicable.

## 8. Deployment Awareness

Current deployment notes are here:

- [backend/deployment.md](backend/deployment.md)

Use these notes as baseline until CI/CD and production manifests are added.
