# API Stubs: Workorders Endpoints (v1)

## Metadata

- Endpoint group name: Workorders API Stubs
- Owner: Unassigned (Backend)
- Date: 2026-05-23
- Version: v1

## Summary

Template-ready endpoint stubs for workorder lifecycle operations.

## Endpoint: List Workorders

### Route

- Method: GET
- Path: /api/v1/workorders/
- Auth required: yes

### Request

#### Headers

- Authorization: Bearer <access-token>

#### Query Parameters

- status: string, optional
- priority: string, optional
- scheduled_for: date, optional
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

## Endpoint: Create Workorder

### Route

- Method: POST
- Path: /api/v1/workorders/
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
  "workorder_number": "WO-0001",
  "customer": 1,
  "title": "Air conditioner service",
  "description": "Inspect and repair unit",
  "priority": "high",
  "status": "created",
  "scheduled_for": "2026-05-24T10:00:00Z"
}
```

### Response

#### Success

- Status code: 201 Created

#### Error Cases

- Status code: 400 Bad Request
- Condition: Invalid lifecycle start state or missing required fields.
- Response shape: `{ "status": ["Invalid initial status value."] }`

## Endpoint: Retrieve/Update/Transition Workorder

### Route

- Method: GET | PATCH
- Path: /api/v1/workorders/{id}/
- Auth required: yes

### Request

#### Headers

- Authorization: Bearer <access-token>

#### Query Parameters

- None

#### Path Parameters

- id: integer, workorder identifier

#### Body

```json
{
  "status": "in_progress"
}
```

### Response

#### Success

- Status code: 200 OK

#### Error Cases

- Status code: 400 Bad Request
- Condition: Invalid lifecycle transition.
- Response shape: `{ "status": ["Cannot move from completed to in_progress."] }`

## Validation Rules

- workorder_number should be unique.
- title and priority are required.
- status transitions must follow lifecycle rules.

## Side Effects

- Data writes: Workorder create/update/transition.
- Event emission: Optional notifications in later phases.
- Cache behavior: None.

## Security Notes

- Authorization rules: Auth required; role checks recommended.
- Rate limiting: Use project-default throttling.
- Input sanitization: Strict serializer validation and transition checks.

## Observability

- Logs emitted: Transition failures and auth denials.
- Metrics: Workorder endpoint latency and failure counts.
- Alerts: Repeated invalid transition attempts.

## Tests

- Unit: Lifecycle transition validation.
- Integration: CRUD and transition API flows with auth.
- Smoke: List/create/transition happy paths.
