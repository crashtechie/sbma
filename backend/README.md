# Backend

## JWT Authentication

The backend uses `djangorestframework-simplejwt` for token-based authentication.

- Access token lifetime: 1 hour
- Refresh token lifetime: 7 days
- Refresh token rotation: enabled
- Blacklist on rotation/logout: enabled

### Endpoints

- `POST /api/auth/token/`
	- Body: `{"username": "root", "password": "your-password"}`
	- Returns: `access` and `refresh` tokens

- `POST /api/auth/token/refresh/`
	- Body: `{"refresh": "<refresh-token>"}`
	- Returns: new `access` token (and new `refresh` token when rotation is enabled)

- `POST /api/auth/logout/`
	- Requires valid `Authorization: Bearer <access-token>` header
	- Body: `{"refresh": "<refresh-token>"}`
	- Blacklists the refresh token and ends the session

### Use Access Token For Protected APIs

Add this header to authenticated requests:

`Authorization: Bearer <access-token>`

## Health Check Access

Health check endpoints use static URLs and require the secret in a request header.

- `GET /health/`
- `GET /api/v1/health/`

Required header:

`X-Health-Check-Key: <HEALTH_CHECK_SECRET_KEY>`

Requests are also restricted by IP allowlist.

Environment variables:

- `HEALTH_CHECK_ALLOWED_IPS`: comma-separated IPs/CIDRs allowed to call health checks (for example: `127.0.0.1,::1,10.0.0.0/24`)
- `HEALTH_CHECK_TRUST_X_FORWARDED_FOR`: set to `True` only when the app is behind a trusted reverse proxy/load balancer

Example:

`curl -H "X-Health-Check-Key: $HEALTH_CHECK_SECRET_KEY" http://localhost:8000/health/`
