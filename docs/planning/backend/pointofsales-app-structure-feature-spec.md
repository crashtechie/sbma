# Feature Spec: Point Of Sales Backend App Structure

## Metadata

- Feature name: Point Of Sales Domain Backend Foundation
- Owner: Unassigned (Backend)
- Date: 2026-05-23
- Status: proposed
- Related issue: TBD

## Problem Statement

The pointofsales app is present but not yet defined as a working backend domain. Without a planning guide, POS endpoints, transaction flow, and inventory/customer links may be implemented inconsistently.

## Goals

- Define phase-1 POS domain model and transaction flow boundaries.
- Plan API structure and backend routing for POS operations.
- Establish consistent module responsibilities and testing strategy.
- Align POS data flow with customer, inventory, and finance integrations.

## Non-Goals

- Full cashier UI implementation.
- Hardware integration (barcode scanner, receipt printers).
- Omnichannel order orchestration.

## User Stories

- As a cashier or operator, I want sales transactions captured reliably so business reporting and inventory updates are accurate.
- As a backend developer, I want defined POS workflow boundaries to implement and test safely.
- As a maintainer, I want integration-safe planning across apps before coding begins.

## Scope

### In Scope

- Register pointofsales app in Django settings.
- Define initial Sale and SaleItem model baseline.
- Add API namespace for POS operations under api/v1/pointofsales/.
- Define initial integration points with customers, inventory, and finance.
- Add unit and integration tests for transaction creation and validation.

### Out Of Scope

- Real-time hardware peripherals.
- Complex discount engines and campaign rules.
- Multi-branch settlement automation.

## Technical Design

- Architecture notes:
  - Keep POS logic in backend/pointofsales/ with explicit service orchestration.
  - Handle line-item calculations and totals in service layer.
  - Keep external app writes explicit and test-covered.
- Data model changes:
  - Add Sale model with fields such as sale_number, customer, subtotal, tax_amount, total_amount, status, created_at.
  - Add SaleItem model with sale, inventory_item, quantity, unit_price, line_total.
  - Use explicit relationships:
    - `Sale.customer = ForeignKey("customers.Customer", on_delete=PROTECT, related_name="sales")`
    - `SaleItem.sale = ForeignKey("pointofsales.Sale", on_delete=CASCADE, related_name="items")`
    - `SaleItem.inventory_item = ForeignKey("inventory.InventoryItem", on_delete=PROTECT, related_name="sale_items")`
  - Add uniqueness/indexes for sale_number and created_at.
- API changes:
  - Introduce /api/v1/pointofsales/sales/ list/create.
  - Introduce /api/v1/pointofsales/sales/{id}/ retrieve/update/cancel.
- UI changes:
  - None in this backend plan.

## Proposed App Internal Structure

```text
backend/pointofsales/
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
   - Add pointofsales to INSTALLED_APPS.
2. API routing
   - Add api/v1/pointofsales/ include in project urls.
3. Migrations
   - Create initial sale and sale item migrations.
4. Documentation
   - Add POS endpoint contract and integration notes.

## Security And Privacy

- Auth implications:
  - POS APIs require authenticated access.
- Data sensitivity:
  - Sales data is commercially sensitive and should not be over-logged.
- Validation and abuse prevention:
  - Validate quantity, unit price, and total calculations server-side.
  - Enforce permission checks and bounded pagination.

## Testing Strategy

- Unit tests:
  - Model rules, calculation helpers, and serializer validation.
- Integration tests:
  - Sale creation and update workflows with auth and validation failures.
- Smoke tests:
  - Core POS endpoints and migrations run successfully.

## Rollout Plan

1. Development
   - Implement models, calculation services, APIs, and routes.
2. Verification
   - Run POS unit/integration tests and migration checks.
3. Release
   - Merge with explicit cross-app dependency validation.

## Risks And Mitigations

- Risk: Incorrect sale totals from inconsistent calculation paths.
- Mitigation: Centralize calculations in one service and test thoroughly.

- Risk: Cross-app write failures cause partial transactions.
- Mitigation: Use transaction boundaries and error-safe orchestration.

## Acceptance Criteria

- [ ] pointofsales app is registered and routed.
- [ ] Sale and SaleItem models plus migrations are in place.
- [ ] POS endpoints are available under api/v1/pointofsales/.
- [ ] Core calculations and state changes are validated server-side.
- [ ] Tests cover model, service, and API flows including validation failures.
- [ ] Backend API docs include POS endpoints.

## Open Questions

- Should POS sale numbers be sequential, prefixed, or UUID-based?
- What cancellation/refund states are required in phase 1?
