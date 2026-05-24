# Backend Domain Relationship Models

## Purpose

Define explicit cross-app model relationships for phase-1 backend implementation.

## Relationship Principles

- Use explicit Django ForeignKey fields for cross-domain links.
- Keep delete behavior conservative to preserve transaction history.
- Prefer deactivation (`is_active`) over hard deletion for master records.

## Proposed Relationships

## 1. Customer To WorkOrder

- Model link:
  - `WorkOrder.customer = models.ForeignKey("customers.Customer", on_delete=models.PROTECT, related_name="workorders")`
- Rationale:
  - Prevent deleting customers that still have operational service history.

## 2. Customer To Sale

- Model link:
  - `Sale.customer = models.ForeignKey("customers.Customer", on_delete=models.PROTECT, related_name="sales")`
- Rationale:
  - Preserve point-of-sale history and auditability.

## 3. Sale To SaleItem

- Model link:
  - `SaleItem.sale = models.ForeignKey("pointofsales.Sale", on_delete=models.CASCADE, related_name="items")`
- Rationale:
  - Sale items are dependent rows and should be removed if parent sale is removed in controlled admin/migration contexts.

## 4. SaleItem To InventoryItem (Product)

- Model link:
  - `SaleItem.inventory_item = models.ForeignKey("inventory.InventoryItem", on_delete=models.PROTECT, related_name="sale_items")`
- Rationale:
  - Preserve sale item references to historical products.

## 5. InventoryItem To Vendor

- Model link:
  - `InventoryItem.vendor = models.ForeignKey("vendors.Vendor", on_delete=models.PROTECT, related_name="inventory_items", null=True, blank=True)`
- Rationale:
  - Tie products/services to suppliers while allowing phased adoption for existing items.

## 6. Optional WorkOrder To InventoryItem

- Model link (optional phase 2):
  - `WorkOrderItem.workorder = models.ForeignKey("workorders.WorkOrder", on_delete=models.CASCADE, related_name="items")`
  - `WorkOrderItem.inventory_item = models.ForeignKey("inventory.InventoryItem", on_delete=models.PROTECT, related_name="workorder_items")`
- Rationale:
  - Supports service parts usage tracking without blocking phase-1 delivery.

## Referential Integrity Rules

- Customer delete behavior: PROTECT when linked to sales/workorders.
- Vendor delete behavior: PROTECT when linked to inventory items.
- Inventory item delete behavior: PROTECT when linked to sale/workorder items.
- Parent-child row cleanup: CASCADE only for dependent detail rows like `SaleItem`.

## Migration Sequence

1. Create master tables (`customers`, `vendors`, `inventory`).
2. Create transactional tables (`sales`, `workorders`).
3. Create detail/link tables (`sale_items`, optional `workorder_items`).
4. Add indexes for all FK columns and high-frequency filters.

## Validation And Tests

- Unit tests:
  - FK constraints and protected-delete behavior.
- Integration tests:
  - Create sale/workorder with valid customer/item links.
  - Verify protected delete errors for linked records.
- Smoke tests:
  - Migrations run cleanly and relationship queries execute.

## Cross-Links

- Customers spec: [./customers-app-structure-feature-spec.md](./customers-app-structure-feature-spec.md)
- Inventory spec: [./inventory-app-structure-feature-spec.md](./inventory-app-structure-feature-spec.md)
- Point of sales spec: [./pointofsales-app-structure-feature-spec.md](./pointofsales-app-structure-feature-spec.md)
- Vendors spec: [./vendors-app-structure-feature-spec.md](./vendors-app-structure-feature-spec.md)
- Workorders spec: [./workorders-app-structure-feature-spec.md](./workorders-app-structure-feature-spec.md)
