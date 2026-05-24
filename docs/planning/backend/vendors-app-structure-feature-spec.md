# Feature Spec: Vendors Backend App Structure

## Metadata

- Feature name: Vendors Domain Backend Foundation
- Owner: Unassigned (Backend)
- Date: 2026-05-23
- Status: proposed
- Related issue: TBD

## Problem Statement

The `vendors` Django app has been scaffolded but is not yet integrated into project configuration or domain workflows. Without a concrete structure plan, implementation can drift in model shape, API contract, and test coverage.

## Goals

- Define a clear domain model baseline for vendor records.
- Plan app integration into Django settings and API routing.
- Establish consistent backend module responsibilities (models, serializers, views, admin, tests).
- Ensure migration safety and verification steps are explicit.

## Non-Goals

- Full purchasing workflow implementation across multiple apps.
- Frontend screens or client SDK implementation.
- Reporting/analytics endpoints beyond core vendor CRUD.

## User Stories

- As an operations user, I want vendors stored with contact and status data so purchasing and inventory flows can reference trusted suppliers.
- As a backend developer, I want a defined app structure so new endpoints and tests follow one predictable pattern.
- As a maintainer, I want migration and validation criteria so schema changes are safe and auditable.

## Scope

### In Scope

- Register `vendors` app in Django settings.
- Define initial vendor domain entities and constraints.
- Add API namespace for vendor CRUD endpoints under `api/v1/vendors/`.
- Add Django admin registration for vendor management.
- Add unit and integration tests for model validation and API behavior.
- Add migration and rollout checks.

### Out Of Scope

- Purchase order creation logic.
- Vendor payment/reconciliation workflows.
- Bulk import/export pipeline implementation.

## Technical Design

- Architecture notes:
  - Keep vendors as a standalone domain app in `backend/vendors/`.
  - Use DRF viewsets or class-based API views under app-local routing.
  - Keep shared auth/security behavior aligned with global project settings.
- Data model changes:
  - Add `Vendor` model with fields such as `name`, `code`, `email`, `phone`, `address`, `is_active`, `created_at`, `updated_at`.
  - Add constraints for uniqueness (`code`) and indexed lookup fields (`name`, `is_active`).
  - Define supplier relationship target in inventory domain:
    - `InventoryItem.vendor = ForeignKey("vendors.Vendor", on_delete=PROTECT, related_name="inventory_items", null=True, blank=True)`
  - Optional follow-up model: `VendorContact` for multiple contacts per vendor.
- API changes:
  - Introduce `/api/v1/vendors/` list/create.
  - Introduce `/api/v1/vendors/{id}/` retrieve/update/deactivate.
  - Require authenticated access unless explicitly documented otherwise.
- UI changes:
  - None in this backend plan.

## Proposed App Internal Structure

```text
backend/vendors/
  admin.py
  apps.py
  models.py
  migrations/
  serializers.py
  urls.py
  views.py
  services.py           # optional orchestration for domain logic
  selectors.py          # optional query helpers for reuse
  tests/
    test_models.py
    test_api.py
    test_admin.py
```

## Integration Plan

1. App registration
   - Add `vendors` to `INSTALLED_APPS` in `backend/config/settings.py`.
2. API routing
   - Add `path("api/v1/vendors/", include("vendors.urls"))` in `backend/config/urls.py`.
3. Migrations
   - Create initial migration for vendor tables and constraints.
4. Documentation
   - Extend backend API reference when endpoints are implemented.

## Security And Privacy

- Auth implications:
  - Vendor endpoints should default to authenticated requests.
  - Admin actions restricted to staff users.
- Data sensitivity:
  - Contact data (email/phone/address) is business-sensitive and should not be logged excessively.
- Validation and abuse prevention:
  - Normalize and validate vendor code format.
  - Enforce server-side validation for required fields and uniqueness.
  - Add pagination and filtering limits on list endpoints.

## Testing Strategy

- Unit tests:
  - Model constraints and field validation.
  - Serializer validation and normalized data behavior.
- Integration tests:
  - Auth-protected CRUD endpoint behavior.
  - Error handling for duplicate vendor code and invalid payloads.
- Smoke tests:
  - Migrations apply cleanly.
  - Core vendor list and create endpoints respond in local environment.

## Rollout Plan

1. Development
   - Implement model, serializer, admin, and API routes.
   - Generate and review migrations.
2. Verification
   - Run unit/integration tests for vendors app.
   - Validate endpoint auth and response contracts.
3. Release
   - Merge behind stable API namespace.
   - Monitor logs for validation and permission errors.

## Risks And Mitigations

- Risk: Vendor schema may need near-term expansion (banking terms, categories).
- Mitigation: Keep model extensible with optional fields and follow-up migration plan.

- Risk: Duplicate vendor entries due to inconsistent code standards.
- Mitigation: Enforce unique vendor code and normalization in serializer/service layer.

- Risk: Cross-app dependency creep into vendors app.
- Mitigation: Keep domain boundaries explicit; use service layer for integrations.

## Acceptance Criteria

- [ ] `vendors` app is registered and routable in backend configuration.
- [ ] Initial `Vendor` model and migration are created with uniqueness and index constraints.
- [ ] Vendor CRUD API endpoints are implemented under `api/v1/vendors/` with auth.
- [ ] Admin registration supports create/edit/deactivate workflows.
- [ ] Tests cover model rules, API success cases, and key validation failures.
- [ ] Backend documentation is updated with vendor endpoint contract.

## Open Questions

- Should vendor `code` be user-provided, auto-generated, or both?
- Do we need soft-delete semantics beyond `is_active` in phase 1?
- Should `VendorContact` ship in phase 1 or as a follow-up milestone?
