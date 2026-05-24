# API Stubs: Point Of Sales Endpoints (v1)

## Metadata

- Endpoint group name: Point Of Sales API Stubs
- Owner: Unassigned (Backend)
- Date: 2026-05-23
- Version: v1

## Summary

Template-ready endpoint stubs for POS sale workflows.

## Endpoint: List Sales

### Route

- Method: GET
- Path: /api/v1/pointofsales/sales/
- Auth required: yes

### Request

#### Headers

- Authorization: Bearer <access-token>

#### Query Parameters

- customer_id: integer, optional
- status: string, optional
- page: integer, optional

#### Path Parameters

- None

#### Body

- None

### Response

#### Success

- Status code: 200 OK

#### Error Cases

- Status code: 401 Unauthorized
- Condition: Missing or invalid token.
- Response shape: `{ "detail": "Authentication credentials were not provided." }`

## Endpoint: Create Sale

### Route

- Method: POST
- Path: /api/v1/pointofsales/sales/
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
  "sale_number": "POS-0001",
  "customer": 1,
  "items": [
    {
      "inventory_item": 1,
      "quantity": 2,
      "unit_price": "15.00"
    }
  ],
  "tax_amount": "1.50"
}
```

### Response

#### Success

- Status code: 201 Created

#### Error Cases

- Status code: 400 Bad Request
- Condition: Invalid quantity, unit price, or item reference.
- Response shape: `{ "items": ["Invalid inventory item reference."] }`

## Endpoint: Retrieve/Update/Cancel Sale

### Route

- Method: GET | PATCH
- Path: /api/v1/pointofsales/sales/{id}/
- Auth required: yes

### Request

#### Headers

- Authorization: Bearer <access-token>

#### Query Parameters

- None

#### Path Parameters

- id: integer, sale identifier

#### Body

```json
{
  "status": "canceled"
}
```

### Response

#### Success

- Status code: 200 OK

#### Error Cases

- Status code: 400 Bad Request
- Condition: Invalid sale status transition.
- Response shape: `{ "status": ["Cannot cancel completed sale."] }`

## Validation Rules

- item quantity must be greater than zero.
- unit_price must be non-negative decimal.
- total and line totals must be server-calculated and validated.

## Side Effects

- Data writes: Sale and sale item records.
- Event emission: Optional inventory/finance events in later phases.
- Cache behavior: None.

## Security Notes

- Authorization rules: Auth required for all POS operations.
- Rate limiting: Apply project-default throttling.
- Input sanitization: Strict serializer and service validation.

## Observability

- Logs emitted: Transaction creation/update failures.
- Metrics: Sale throughput, latency, error rate.
- Alerts: High failure rate on sale creation.

## Tests

- Unit: Calculation and validation helpers.
- Integration: Sale create/update/cancel flows.
- Smoke: Core sales endpoints return expected responses.
