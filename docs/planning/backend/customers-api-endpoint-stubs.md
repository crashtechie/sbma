# API Stubs: Customers Endpoints (v1)

## Metadata

- Endpoint group name: Customers API Stubs
- Owner: Unassigned (Backend)
- Date: 2026-05-23
- Version: v1

## Summary

Template-ready endpoint stubs for customer list/create and detail lifecycle operations.

## Endpoint: List Customers

### Route

- Method: GET
- Path: /api/v1/customers/
- Auth required: yes

### Request

#### Headers

- Authorization: Bearer <access-token>

#### Query Parameters

- search: string, optional, name/email search term
- is_active: boolean, optional, active filter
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
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 1,
      "customer_code": "CUST-0001",
      "first_name": "Jane",
      "last_name": "Doe",
      "email": "jane@example.com",
      "phone": "+10000000000",
      "is_active": true,
      "created_at": "2026-05-23T00:00:00Z"
    }
  ]
}
```

#### Error Cases

- Status code: 401 Unauthorized
- Condition: Missing or invalid token.
- Response shape: `{ "detail": "Authentication credentials were not provided." }`

## Endpoint: Create Customer

### Route

- Method: POST
- Path: /api/v1/customers/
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
  "customer_code": "CUST-0001",
  "first_name": "Jane",
  "last_name": "Doe",
  "email": "jane@example.com",
  "phone": "+10000000000"
}
```

### Response

#### Success

- Status code: 201 Created

```json
{
  "id": 1,
  "customer_code": "CUST-0001",
  "first_name": "Jane",
  "last_name": "Doe",
  "email": "jane@example.com",
  "phone": "+10000000000",
  "is_active": true
}
```

#### Error Cases

- Status code: 400 Bad Request
- Condition: Invalid payload or duplicate customer_code.
- Response shape: `{ "customer_code": ["customer_code already exists"] }`

## Endpoint: Retrieve/Update/Deactivate Customer

### Route

- Method: GET | PATCH
- Path: /api/v1/customers/{id}/
- Auth required: yes

### Request

#### Headers

- Authorization: Bearer <access-token>

#### Query Parameters

- None

#### Path Parameters

- id: integer, customer identifier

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
- Condition: Customer id does not exist.
- Response shape: `{ "detail": "Not found." }`

## Validation Rules

- customer_code must be unique.
- first_name and last_name are required.
- email must be valid when provided.

## Side Effects

- Data writes: Creates or updates customer records.
- Event emission: None in phase 1.
- Cache behavior: None.

## Security Notes

- Authorization rules: Authenticated access required.
- Rate limiting: Apply project default throttling when enabled.
- Input sanitization: Serializer-based validation and normalization.

## Observability

- Logs emitted: Request/validation logs.
- Metrics: Endpoint latency and error rate.
- Alerts: Elevated 4xx/5xx rates.

## Tests

- Unit: Serializer and model validation.
- Integration: CRUD + auth behavior.
- Smoke: List/create/retrieve happy paths.
