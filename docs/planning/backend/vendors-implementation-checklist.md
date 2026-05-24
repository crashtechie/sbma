# Vendors Backend Implementation Checklist

Last updated: 2026-05-23

## Goal

Implement a production-ready backend foundation for the `vendors` Django app, including model, API, admin, and test coverage.

## Milestone 1: App Wiring And Baseline Model

Reference spec:

- [Vendors App Structure Feature Spec](./vendors-app-structure-feature-spec.md)

### Deliverables

- [ ] Add `vendors` to `INSTALLED_APPS` in backend settings.
- [ ] Define initial `Vendor` model fields and metadata.
- [ ] Create and review initial migration.
- [ ] Register `Vendor` model in Django admin.

### Validation

- [ ] Django startup succeeds with app registered.
- [ ] Migration applies cleanly on local sqlite database.
- [ ] Admin shows vendor model with expected fields.

## Milestone 2: API Surface And Routing

### Deliverables

- [ ] Add app-local API routing in `vendors/urls.py`.
- [ ] Add list/create endpoint at `api/v1/vendors/`.
- [ ] Add retrieve/update/deactivate endpoint at `api/v1/vendors/{id}/`.
- [ ] Wire vendor routes into project URL config.

### Validation

- [ ] Authenticated request can list vendors.
- [ ] Valid create request persists vendor data.
- [ ] Invalid payloads return consistent 400 responses.

## Milestone 3: Validation, Domain Rules, And Query Behavior

### Deliverables

- [ ] Enforce unique vendor code and required field validation.
- [ ] Add filtering/search for common fields (name, code, active status).
- [ ] Add pagination defaults for list endpoint.
- [ ] Add explicit inactive/deactivate behavior and tests.

### Validation

- [ ] Duplicate vendor code is rejected.
- [ ] Filters return deterministic result sets.
- [ ] Pagination metadata is present and correct.

## Milestone 4: Test Hardening And Docs

### Deliverables

- [ ] Add model unit tests for constraints and normalization.
- [ ] Add API tests for success, validation, and auth failures.
- [ ] Add admin tests or verification notes for staff workflows.
- [ ] Update backend API docs with vendor endpoint contracts.

### Validation

- [ ] Vendor unit and API tests pass in local environment.
- [ ] Documented request/response examples match implementation.

## Cross-Links

- Backend planning index: [./README.md](./README.md)
- Main planning index: [../README.md](../README.md)
- Backend architecture context: [../../architecture/backend-architecture.md](../../architecture/backend-architecture.md)
- Backend API reference: [../../backend/api-reference.md](../../backend/api-reference.md)
