# Backend API Reference

Base URL (local): `http://localhost:8000`

## Authentication

### POST /api/v1/auth/token/

Issue access and refresh tokens.

Request body:

```json
{
  "username": "root",
  "password": "your-password"
}
```

Response includes `access` and `refresh`.

### POST /api/v1/auth/token/refresh/

Refresh access token (and refresh token when rotation is enabled).

Request body:

```json
{
  "refresh": "<refresh-token>"
}
```

### POST /api/v1/auth/logout/

Blacklist a refresh token.

Headers:

- `Authorization: Bearer <access-token>`

Request body:

```json
{
  "refresh": "<refresh-token>"
}
```

Success response: `205 Reset Content`

## Health Check Endpoints

- `GET /health`
- `GET /health/`
- `GET /api/v1/health`
- `GET /api/v1/health/`

Required header:

- `X-Health-Check-Key: <HEALTH_CHECK_SECRET_KEY>`

Access is also restricted by IP allowlist in settings.

## Admin

- `GET /admin/`
