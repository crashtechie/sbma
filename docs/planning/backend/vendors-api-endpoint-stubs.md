# API Stubs: Vendors Endpoints (v1)

## Metadata

- Endpoint group name: Vendors API Stubs
- Owner: Unassigned (Backend)
- Date: 2026-05-23
- Version: v1

## Summary

Template-ready endpoint stubs for vendor listing, creation, and detail operations.

## Endpoint: List Vendors

### Route

- Method: GET
- Path: /api/v1/vendors/
- Auth required: yes

### Request

#### Headers

- Authorization: Bearer <access-token>

#### Query Parameters

- search: string, optional
- is_active: boolean, optional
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

## Endpoint: Create Vendor

### Route

- Method: POST
- Path: /api/v1/vendors/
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
  "code": "VEND-0001",
  "name": "Acme Supply",
  "email": "hello@acme.example",
  "phone": "+10000000000",
  "address": "123 Main Street"
}
```

### Response

#### Success

- Status code: 201 Created

#### Error Cases

- Status code: 400 Bad Request
- Condition: Invalid payload or duplicate code.
- Response shape: `{ "code": ["code already exists"] }`

## Endpoint: Retrieve/Update/Deactivate Vendor

### Route

- Method: GET | PATCH
- Path: /api/v1/vendors/{id}/
- Auth required: yes

### Request

#### Headers

- Authorization: Bearer <access-token>

#### Query Parameters

- None

#### Path Parameters

- id: integer, vendor identifier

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
- Condition: Vendor id does not exist.
- Response shape: `{ "detail": "Not found." }`

## Validation Rules

- code must be unique.
- name is required.
- email must be valid when provided.

## Side Effects

- Data writes: Vendor create/update/deactivate actions.
- Event emission: None in phase 1.
- Cache behavior: None.

## Security Notes

- Authorization rules: Authenticated access required.
- Rate limiting: Apply project default when enabled.
- Input sanitization: Serializer-level validation.

## Observability

- Logs emitted: Auth and validation failures.
- Metrics: Endpoint latency and error ratio.
- Alerts: Elevated failures or unusual request volume.

## Tests

- Unit: Model and serializer validation.
- Integration: CRUD with auth and failure cases.
- Smoke: Core vendor endpoints respond in local environment.
