# Inventory Backend Implementation Checklist

Last updated: 2026-05-23

## Goal

Implement a production-ready backend foundation for the inventory app, including item model, vendor relationship, APIs, stock adjustments, and tests.

## Milestone 1: App Wiring And Baseline Model

Reference spec:

- [Inventory App Structure Feature Spec](./inventory-app-structure-feature-spec.md)

### Deliverables

- [ ] Add inventory to INSTALLED_APPS.
- [ ] Define InventoryItem model with SKU and stock fields.
- [ ] Add optional vendor foreign key to InventoryItem.
- [ ] Create and review initial migration.
- [ ] Register InventoryItem in Django admin.

### Validation

- [ ] Backend startup succeeds with inventory app registration.
- [ ] Migration applies cleanly.
- [ ] Admin exposes inventory item records with vendor relation.

## Milestone 2: API Surface And Routing

### Deliverables

- [ ] Add inventory/urls.py and route include in project urls.
- [ ] Add items list/create endpoint at api/v1/inventory/items/.
- [ ] Add items retrieve/update/deactivate endpoint at api/v1/inventory/items/{id}/.
- [ ] Add stock adjustment endpoint at api/v1/inventory/items/{id}/adjust-stock/.
- [ ] Require authenticated access for endpoints.

### Validation

- [ ] Valid item create request persists correctly.
- [ ] Invalid stock and pricing payloads return stable 400 responses.
- [ ] Unauthorized requests are denied.

## Milestone 3: Stock Rules And Query Behavior

### Deliverables

- [ ] Implement service-layer stock adjustment rules.
- [ ] Add search/filter on sku, name, type, and active status.
- [ ] Add pagination defaults and limits.

### Validation

- [ ] Stock cannot go negative.
- [ ] Filtered queries return deterministic results.
- [ ] Pagination metadata is present and correct.

## Milestone 4: Test Hardening And Docs

### Deliverables

- [ ] Add model and serializer unit tests.
- [ ] Add API integration tests for CRUD and stock adjustment workflows.
- [ ] Add service tests for adjustment edge cases.
- [ ] Update backend API docs with inventory endpoint contracts.

### Validation

- [ ] Inventory tests pass locally.
- [ ] Documentation matches implementation behavior.

## Cross-Links

- Backend planning index: [./README.md](./README.md)
- Main planning index: [../README.md](../README.md)
- Backend architecture context: [../../architecture/backend-architecture.md](../../architecture/backend-architecture.md)
- Backend API reference: [../../backend/api-reference.md](../../backend/api-reference.md)
- Relationship model plan: [./domain-relationship-models.md](./domain-relationship-models.md)
