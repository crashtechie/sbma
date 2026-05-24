# Frontend Milestone 3: Auth API Endpoint Spec

## Metadata

- Endpoint group name: Frontend Authentication Client Endpoints
- Owner: Unassigned (Frontend + Backend)
- Date: 2026-05-23
- Version: v1

## Summary

This document pre-fills endpoint contracts needed by the frontend authentication flow for Milestone 3.

## Endpoint: Issue Token Pair

### Route

- Method: POST
- Path: /api/v1/auth/token/
- Auth required: no

### Request

#### Headers

- Content-Type: application/json

#### Query Parameters

- None

#### Path Parameters

- None

#### Body

```json
{
  "username": "root",
  "password": "your-password"
}
```

### Response

#### Success

- Status code: 200 OK

```json
{
  "access": "<jwt-access-token>",
  "refresh": "<jwt-refresh-token>"
}
```

#### Error Cases

- Status code: 400 Bad Request
- Condition: Invalid credentials or malformed body.
- Response shape:

```json
{
  "detail": "No active account found with the given credentials"
}
```

### Validation Rules

- `username` must be provided.
- `password` must be provided.

### Side Effects

- Data writes: may update last-login depending on JWT settings.
- Event emission: none currently.
- Cache behavior: none.

### Security Notes

- Authorization rules: public endpoint, credential-based authentication.
- Rate limiting: not configured in current backend docs.
- Input sanitization: DRF serializer validation and auth backend handling.

### Observability

- Logs emitted: Django/DRF request logs if enabled.
- Metrics: none explicitly configured.
- Alerts: none explicitly configured.

### Tests

- Unit: verify response shape on valid and invalid credentials.
- Integration: login flow from frontend form to token storage.
- Smoke: endpoint returns tokens in local environment.

## Endpoint: Refresh Access Token

### Route

- Method: POST
- Path: /api/v1/auth/token/refresh/
- Auth required: no (refresh token in request body)

### Request

#### Headers

- Content-Type: application/json

#### Query Parameters

- None

#### Path Parameters

- None

#### Body

```json
{
  "refresh": "<refresh-token>"
}
```

### Response

#### Success

- Status code: 200 OK

```json
{
  "access": "<new-jwt-access-token>",
  "refresh": "<new-jwt-refresh-token>"
}
```

Note: backend configuration has refresh rotation enabled. Frontend should safely handle receiving a new refresh token.

#### Error Cases

- Status code: 401 Unauthorized
- Condition: Refresh token is expired, blacklisted, or invalid.
- Response shape:

```json
{
  "detail": "Token is invalid or expired",
  "code": "token_not_valid"
}
```

### Validation Rules

- `refresh` token must be present and syntactically valid JWT.

### Side Effects

- Data writes: token blacklist/rotation bookkeeping by SimpleJWT.
- Event emission: none currently.
- Cache behavior: none.

### Security Notes

- Authorization rules: requires valid refresh token.
- Rate limiting: not configured in current backend docs.
- Input sanitization: serializer-level token validation.

### Observability

- Logs emitted: Django/DRF request logs if enabled.
- Metrics: none explicitly configured.
- Alerts: none explicitly configured.

### Tests

- Unit: refresh success and invalid-token paths.
- Integration: auto-refresh behavior in API client.
- Smoke: expired access + valid refresh recovers session.

## Endpoint: Logout And Blacklist Refresh Token

### Route

- Method: POST
- Path: /api/v1/auth/logout/
- Auth required: yes (Bearer access token)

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
  "refresh": "<refresh-token>"
}
```

### Response

#### Success

- Status code: 205 Reset Content

Body: empty.

#### Error Cases

- Status code: 400 Bad Request
- Condition: Missing `refresh` token in request body.
- Response shape:

```json
{
  "detail": "'refresh' token is required."
}
```

- Status code: 400 Bad Request
- Condition: Invalid refresh token.
- Response shape:

```json
{
  "detail": "Invalid refresh token."
}
```

- Status code: 401 Unauthorized
- Condition: Missing or invalid bearer access token.

### Validation Rules

- `Authorization` bearer token must be valid.
- `refresh` must be present in body.

### Side Effects

- Data writes: refresh token is blacklisted.
- Event emission: none currently.
- Cache behavior: none.

### Security Notes

- Authorization rules: protected endpoint via JWT authentication.
- Rate limiting: not configured in current backend docs.
- Input sanitization: token parsing and validation by SimpleJWT.

### Observability

- Logs emitted: Django/DRF request logs if enabled.
- Metrics: none explicitly configured.
- Alerts: none explicitly configured.

### Tests

- Unit: missing token and invalid token error branches.
- Integration: logout clears frontend auth state and denies future refresh.
- Smoke: logout endpoint returns 205 with valid tokens.

## Frontend Implementation Notes

- Store access token in memory when possible.
- Store refresh token in the chosen secure strategy and rotate when refresh response includes a new token.
- On refresh failure, clear auth state and redirect to login.
- On logout success, clear all client auth state immediately.

## Cross-Links

- Backend API reference: [../../backend/api-reference.md](../../backend/api-reference.md)
- Milestone checklist: [./frontend-implementation-checklist.md](./frontend-implementation-checklist.md)
- Feature spec template: [../../templates/api-endpoint-template.md](../../templates/api-endpoint-template.md)
- Frontend auth client contract: [./frontend-auth-client-contract.md](./frontend-auth-client-contract.md)
