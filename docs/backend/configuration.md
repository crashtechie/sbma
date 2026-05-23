# Backend Configuration

## Environment Variables

The backend reads values from `backend/.env` using `python-dotenv`.

### Required

- `DJANGO_SECRET_KEY`
- `DJANGO_DEBUG`
- `DJANGO_ALLOWED_HOSTS`
- `DJANGO_CSRF_TRUSTED_ORIGINS`
- `DATABASE_URL`
- `HEALTH_CHECK_SECRET_KEY`

### Optional With Defaults

- `HEALTH_CHECK_ALLOWED_IPS` (default: `127.0.0.1,::1`)
- `HEALTH_CHECK_TRUST_X_FORWARDED_FOR` (default: `false`)

### Other Values Present In Example

- `ENVIRONMENT`
- `PORT`
- `DJANGO_SETTINGS_MODULE`
- `CORS_ALLOWED_ORIGINS`

## DATABASE_URL Formats

### SQLite

`sqlite:///db.sqlite3`

### PostgreSQL

`postgresql://USER:PASSWORD@HOST:5432/DBNAME`

Supported schemes:

- `sqlite`
- `postgres`
- `postgresql`
- `postgresql+psycopg`

## Startup Validation

Settings module validates environment values during startup and writes failures to:

- `backend/logs/settings_startup_errors.log`

Validation covers:

- Missing required variables
- Invalid boolean values
- Empty CSV values
- Invalid IP/CIDR allowlist values
- Unsupported or malformed database URLs
