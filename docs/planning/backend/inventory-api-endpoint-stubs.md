# API Stubs: Inventory Endpoints (v1)

## Metadata

- Endpoint group name: Inventory API Stubs
- Owner: Unassigned (Backend)
- Date: 2026-05-23
- Version: v1

## Summary

Template-ready endpoint stubs for inventory item management and stock adjustments.

## Endpoint: List Inventory Items

### Route

- Method: GET
- Path: /api/v1/inventory/items/
- Auth required: yes

### Request

#### Headers

- Authorization: Bearer <access-token>

#### Query Parameters

- search: string, optional, sku/name search term
- item_type: string, optional, product|service filter
- is_active: boolean, optional, active filter
- vendor_id: integer, optional, vendor filter
- page: integer, optional, pagination index

#### Path Parameters

- None

#### Body

- None

### Response

#### Success

- Status code: 200 OK

```json
{
  "count": 1,
  "results": [
    {
      "id": 1,
      "sku": "SKU-0001",
      "name": "Air Filter",
      "item_type": "product",
      "unit_price": "25.00",
      "stock_quantity": 100,
      "vendor": 1,
      "is_active": true
    }
  ]
}
```

#### Error Cases

- Status code: 401 Unauthorized
- Condition: Missing or invalid token.
- Response shape: `{ "detail": "Authentication credentials were not provided." }`

## Endpoint: Create Inventory Item

### Route

- Method: POST
- Path: /api/v1/inventory/items/
- Auth required: yes

### Request

#### Headers

- Content-Type: application/json
- Authorization: Bearer <access-token>

#### Query Parameters

- None

#### Path Parameters

- None

#### Body

```json
{
  "sku": "SKU-0001",
  "name": "Air Filter",
  "item_type": "product",
  "unit_price": "25.00",
  "cost_price": "10.00",
  "stock_quantity": 100,
  "reorder_level": 20,
  "vendor": 1
}
```

### Response

#### Success

- Status code: 201 Created

#### Error Cases

- Status code: 400 Bad Request
- Condition: Invalid payload or duplicate sku.
- Response shape: `{ "sku": ["sku already exists"] }`

## Endpoint: Retrieve/Update/Deactivate Inventory Item

### Route

- Method: GET | PATCH
- Path: /api/v1/inventory/items/{id}/
- Auth required: yes

### Request

#### Headers

- Authorization: Bearer <access-token>

#### Query Parameters

- None

#### Path Parameters

- id: integer, inventory item identifier

#### Body

```json
{
  "is_active": false
}
```

### Response

#### Success

- Status code: 200 OK

#### Error Cases

- Status code: 404 Not Found
- Condition: Inventory item id does not exist.
- Response shape: `{ "detail": "Not found." }`

## Endpoint: Adjust Stock

### Route

- Method: POST
- Path: /api/v1/inventory/items/{id}/adjust-stock/
- Auth required: yes

### Request

#### Headers

- Content-Type: application/json
- Authorization: Bearer <access-token>

#### Query Parameters

- None

#### Path Parameters

- id: integer, inventory item identifier

#### Body

```json
{
  "adjustment_type": "decrease",
  "quantity": 2,
  "reason": "sale",
  "reference": "POS-0001"
}
```

### Response

#### Success

- Status code: 200 OK

```json
{
  "id": 1,
  "sku": "SKU-0001",
  "stock_quantity": 98
}
```

#### Error Cases

- Status code: 400 Bad Request
- Condition: Invalid adjustment or negative resulting stock.
- Response shape: `{ "quantity": ["Adjustment would result in negative stock."] }`

## Validation Rules

- sku must be unique.
- stock_quantity and prices must be non-negative.
- vendor must reference an existing vendor when provided.

## Side Effects

- Data writes: Inventory item create/update and stock quantity changes.
- Event emission: Optional stock event hooks in later phases.
- Cache behavior: None.

## Security Notes

- Authorization rules: Authenticated access required.
- Rate limiting: Apply project default throttling.
- Input sanitization: Serializer and service-layer validation.

## Observability

- Logs emitted: Stock adjustment events and validation failures.
- Metrics: Item endpoint latency and stock adjustment failures.
- Alerts: Repeated negative-stock attempts or elevated 5xx rates.

## Tests

- Unit: Model and serializer constraints.
- Integration: CRUD and stock adjustment API workflows.
- Smoke: List/create/retrieve/adjust-stock happy paths.
