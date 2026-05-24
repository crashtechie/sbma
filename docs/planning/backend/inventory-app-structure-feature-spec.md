# Feature Spec: Inventory Backend App Structure

## Metadata

- Feature name: Inventory Domain Backend Foundation
- Owner: Unassigned (Backend)
- Date: 2026-05-23
- Status: proposed
- Related issue: TBD

## Problem Statement

The inventory app exists as scaffolded Django files but does not yet define product/service models, stock controls, or supplier relationships. Without a formal plan, inventory logic can diverge across POS, workorders, and procurement use cases.

## Goals

- Define inventory item model baseline for products and services.
- Add explicit relationship with vendors for sourcing.
- Plan stock tracking and movement conventions for phase 1.
- Establish predictable API, admin, and test structure.

## Non-Goals

- Full warehouse optimization and replenishment automation.
- Barcode hardware integrations.
- Multi-location inventory balancing in phase 1.

## User Stories

- As an operator, I want to manage inventory items and stock counts so sales and workorders use accurate product data.
- As a backend developer, I want explicit vendor/item links so procurement and costing flows are consistent.
- As a maintainer, I want testable stock and validation rules to prevent negative or inconsistent inventory states.

## Scope

### In Scope

- Register inventory app in Django settings.
- Define InventoryItem model for products/services.
- Define optional vendor foreign key on inventory item.
- Add API namespace under api/v1/inventory/.
- Add basic stock update workflow and validations.
- Add unit and integration tests for inventory behavior.

### Out Of Scope

- Purchase order lifecycle implementation.
- Real-time reservation engine.
- Advanced forecasting and demand planning.

## Technical Design

- Architecture notes:
  - Keep inventory logic in backend/inventory/.
  - Track stock quantity in inventory item with validated mutation paths.
  - Use explicit service methods for stock adjustments.
- Data model changes:
  - Add InventoryItem model with fields such as sku, name, item_type, description, unit_price, cost_price, stock_quantity, reorder_level, is_active, created_at, updated_at.
  - Add relationship `vendor = ForeignKey("vendors.Vendor", on_delete=PROTECT, null=True, blank=True)`.
  - Add constraints for unique sku and indexed lookup fields (name, sku, is_active).
- API changes:
  - Introduce /api/v1/inventory/items/ list/create.
  - Introduce /api/v1/inventory/items/{id}/ retrieve/update/deactivate.
  - Introduce /api/v1/inventory/items/{id}/adjust-stock/ action endpoint.
- UI changes:
  - None in this backend plan.

## Proposed App Internal Structure

```text
backend/inventory/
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
    test_services.py
```

## Integration Plan

1. App registration
   - Add inventory to INSTALLED_APPS in backend/config/settings.py.
2. API routing
   - Add api/v1/inventory/ include in backend/config/urls.py.
3. Migrations
   - Create initial inventory migration and vendor foreign key relationship.
4. Documentation
   - Extend backend API reference for inventory endpoints.

## Security And Privacy

- Auth implications:
  - Inventory endpoints require authenticated access.
  - Admin edits restricted to staff users.
- Data sensitivity:
  - Unit and cost prices are commercially sensitive.
- Validation and abuse prevention:
  - Enforce non-negative stock and price values.
  - Validate stock adjustment payloads server-side.
  - Apply pagination and filter constraints on list endpoints.

## Testing Strategy

- Unit tests:
  - SKU uniqueness, non-negative numeric validations, vendor relationship behavior.
- Integration tests:
  - Auth-protected CRUD and stock adjustment workflows.
- Smoke tests:
  - Migrations and core inventory endpoints run in local environment.

## Rollout Plan

1. Development
   - Implement inventory item model, relations, serializers, APIs, and admin.
2. Verification
   - Run inventory unit/integration tests and migration checks.
3. Release
   - Merge with stable endpoint contract and monitoring checks.

## Risks And Mitigations

- Risk: Negative stock due to unvalidated adjustments.
- Mitigation: Centralize adjustments in service layer with strict checks.

- Risk: Missing vendor links reduce procurement traceability.
- Mitigation: Add optional vendor FK in phase 1 and evolve to stricter rules later.

## Acceptance Criteria

- [ ] inventory app is registered and routed.
- [ ] InventoryItem model and migration include SKU constraints and vendor FK.
- [ ] Inventory endpoints are available under api/v1/inventory/.
- [ ] Stock adjustment behavior is validated and tested.
- [ ] Tests cover model, API, and service-layer stock rules.
- [ ] Backend API docs include inventory endpoint contracts.

## Open Questions

- Should services (non-stock items) use null stock_quantity or zero-by-convention?
- When should vendor FK become required for inventory items?
