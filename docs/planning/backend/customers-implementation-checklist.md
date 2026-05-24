# Customers Backend Implementation Checklist

Last updated: 2026-05-23

## Goal

Implement a production-ready backend foundation for the customers app, including model, API, admin, and test coverage.

## Milestone 1: App Wiring And Baseline Model

Reference spec:

- [Customers App Structure Feature Spec](./customers-app-structure-feature-spec.md)

### Deliverables

- [ ] Add customers to INSTALLED_APPS.
- [ ] Define initial Customer model fields and constraints.
- [ ] Create and review initial migration.
- [ ] Register Customer in Django admin.

### Validation

- [ ] Backend starts successfully with app registration.
- [ ] Migration applies cleanly on local database.
- [ ] Admin shows customer records with expected fields.

## Milestone 2: API Surface And Routing

### Deliverables

- [ ] Add app-local routing in customers/urls.py.
- [ ] Add list/create endpoint at api/v1/customers/.
- [ ] Add retrieve/update/deactivate endpoint at api/v1/customers/{id}/.
- [ ] Wire customer routes in project urls.

### Validation

- [ ] Authenticated requests can list and create customers.
- [ ] Invalid payloads return stable 400 responses.
- [ ] Duplicate customer_code is rejected.

## Milestone 3: Validation And Query Behavior

### Deliverables

- [ ] Enforce server-side validation and normalization.
- [ ] Add filtering and search for customer fields.
- [ ] Add pagination defaults for list endpoints.

### Validation

- [ ] Filters return deterministic results.
- [ ] Pagination metadata is present and correct.

## Milestone 4: Test Hardening And Docs

### Deliverables

- [ ] Add model and serializer unit tests.
- [ ] Add API integration tests for auth and validation paths.
- [ ] Update backend API docs with customer endpoint contract.

### Validation

- [ ] Customer tests pass locally.
- [ ] Docs match implemented request/response behavior.

## Cross-Links

- Backend planning index: [./README.md](./README.md)
- Main planning index: [../README.md](../README.md)
- Backend architecture context: [../../architecture/backend-architecture.md](../../architecture/backend-architecture.md)
- Backend API reference: [../../backend/api-reference.md](../../backend/api-reference.md)
