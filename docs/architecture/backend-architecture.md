# Backend Architecture

## Core Module Layout

- `config/settings.py`: environment parsing, database selection, and security-critical settings
- `config/urls.py`: route registration for admin, auth, and health endpoints
- `config/auth_views.py`: logout endpoint with refresh token blacklist logic
- `config/health_views.py`: secure health check class with header and IP allowlist gating
- `manage.py`: Django command entry point

## Configuration Strategy

Backend startup uses strict environment validation:

- Required values fail startup immediately.
- Errors are written to `backend/logs/settings_startup_errors.log`.
- Boolean and CSV-style values are normalized and validated.
- `DATABASE_URL` is parsed for sqlite and postgres schemes.

## Authentication Behavior

- Access token lifetime: 1 hour
- Refresh token lifetime: 7 days
- Refresh rotation: enabled
- Blacklist after rotation/logout: enabled

## Health Check Behavior

Health requests must satisfy all checks:

1. Header `X-Health-Check-Key` must match configured secret.
2. Request IP must be inside allowed CIDR list.

If either check fails, endpoint returns `404`.
