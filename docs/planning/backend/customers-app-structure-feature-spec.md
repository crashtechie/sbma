# Feature Spec: Customers Backend App Structure

## Metadata

- Feature name: Customers Domain Backend Foundation
- Owner: Unassigned (Backend)
- Date: 2026-05-23
- Status: proposed
- Related issue: TBD

## Problem Statement

The customers app exists as scaffolded Django files but does not yet define a stable domain model, API contract, or test baseline. Without a planning guide, customer-related implementation can become inconsistent across validation, endpoints, and admin workflows.

## Goals

- Define a clear customer domain baseline for core records and statuses.
- Plan app integration with backend settings and API routing.
- Establish consistent module responsibilities for models, serializers, views, admin, and tests.
- Make migration safety and verification criteria explicit.

## Non-Goals

- CRM automation or marketing workflows.
- Frontend UI implementation.
- Advanced analytics or segmentation logic in phase 1.

## User Stories

- As an operations user, I want to maintain customer profiles so orders and service flows can reference valid customer records.
- As a backend developer, I want predictable app structure so new customer endpoints and tests follow one pattern.
- As a maintainer, I want migration and rollout checks to reduce schema and API regressions.

## Scope

### In Scope

- Register customers app in Django settings.
- Define initial Customer model and validation constraints.
- Add API namespace for customer CRUD under api/v1/customers/.
- Add Django admin registration for customer management.
- Add unit and integration tests for model and API behavior.

### Out Of Scope

- Customer loyalty program logic.
- Campaign and communication tooling.
- Full customer import pipeline automation.

## Technical Design

- Architecture notes:
  - Keep customers as standalone domain app in backend/customers/.
  - Use DRF class-based views or viewsets with app-local routing.
  - Keep auth and permissions consistent with project defaults.
- Data model changes:
  - Add Customer model with fields such as first_name, last_name, customer_code, email, phone, is_active, created_at, updated_at.
  - Enforce uniqueness for customer_code and indexed lookups for email and is_active.
- API changes:
  - Introduce /api/v1/customers/ list/create endpoint.
  - Introduce /api/v1/customers/{id}/ retrieve/update/deactivate endpoint.
- UI changes:
  - None in this backend plan.

## Proposed App Internal Structure

```text
backend/customers/
  admin.py
  apps.py
  models.py
  migrations/
  serializers.py
  urls.py
  views.py
  services.py
  selectors.py
  tests/
    test_models.py
    test_api.py
    test_admin.py
```

## Integration Plan

1. App registration
   - Add customers to INSTALLED_APPS in backend/config/settings.py.
2. API routing
   - Add path for api/v1/customers/ in backend/config/urls.py.
3. Migrations
   - Create initial migration for customer tables and constraints.
4. Documentation
   - Extend backend API reference for customer endpoints.

## Security And Privacy

- Auth implications:
  - Customer endpoints should require authenticated access.
  - Admin actions are staff-only.
- Data sensitivity:
  - Contact data should be treated as business-sensitive.
- Validation and abuse prevention:
  - Validate customer_code format and uniqueness.
  - Enforce server-side validation for required fields and pagination limits.

## Testing Strategy

- Unit tests:
  - Model constraints and serializer validation.
- Integration tests:
  - Auth-protected CRUD behavior and duplicate-code failures.
- Smoke tests:
  - Migrations apply and core endpoints respond locally.

## Rollout Plan

1. Development
   - Implement model, serializer, admin, and API routes.
2. Verification
   - Run customer unit and integration tests.
3. Release
   - Merge under stable API namespace and monitor errors.

## Risks And Mitigations

- Risk: Duplicate or low-quality customer records.
- Mitigation: Strong validation, uniqueness constraints, and normalization.

- Risk: Future schema expansion pressure.
- Mitigation: Keep model extensible with additive migration strategy.

## Acceptance Criteria

- [ ] customers app is registered and routable.
- [ ] Initial Customer model and migration exist with key constraints.
- [ ] Customer CRUD endpoints exist under api/v1/customers/.
- [ ] Admin registration supports create/edit/deactivate workflows.
- [ ] Tests cover model, API, and key validation failures.
- [ ] Backend API docs include customer endpoints.

## Open Questions

- Should customer_code be auto-generated or user-specified?
- Do we need soft-delete history beyond is_active in phase 1?
