# Workorders Backend Implementation Checklist

Last updated: 2026-05-23

## Goal

Implement a production-ready backend foundation for the workorders app, including lifecycle model, APIs, and tests.

## Milestone 1: App Wiring And Baseline Model

Reference spec:

- [Workorders App Structure Feature Spec](./workorders-app-structure-feature-spec.md)

### Deliverables

- [ ] Add workorders to INSTALLED_APPS.
- [ ] Define WorkOrder model and lifecycle-related fields.
- [ ] Create and review initial migration.
- [ ] Register WorkOrder in Django admin.

### Validation

- [ ] Backend starts with app registration.
- [ ] Migration applies cleanly.
- [ ] Admin displays workorder records as expected.

## Milestone 2: API Surface And Routing

### Deliverables

- [ ] Add workorders/urls.py and project route include.
- [ ] Add list/create endpoint at api/v1/workorders/.
- [ ] Add retrieve/update/status endpoint at api/v1/workorders/{id}/.
- [ ] Apply authentication and permission checks.

### Validation

- [ ] Authenticated requests can access allowed routes.
- [ ] Invalid payloads and status updates return stable errors.

## Milestone 3: Lifecycle Rules And Query Behavior

### Deliverables

- [ ] Implement explicit lifecycle transition rules.
- [ ] Add filtering/search for status, priority, and schedule fields.
- [ ] Add pagination defaults for list endpoint.

### Validation

- [ ] Invalid lifecycle transitions are rejected.
- [ ] Query behavior remains deterministic with filters.

## Milestone 4: Test Hardening And Docs

### Deliverables

- [ ] Add model/lifecycle unit tests.
- [ ] Add API integration tests for auth, validation, and transitions.
- [ ] Update backend API docs with workorder endpoint contracts.

### Validation

- [ ] Workorder tests pass locally.
- [ ] Documentation matches implementation behavior.

## Cross-Links

- Backend planning index: [./README.md](./README.md)
- Main planning index: [../README.md](../README.md)
- Backend architecture context: [../../architecture/backend-architecture.md](../../architecture/backend-architecture.md)
- Backend API reference: [../../backend/api-reference.md](../../backend/api-reference.md)
