# Security And Secrets

## Secret Values In Use

Primary runtime secrets:

- `DJANGO_SECRET_KEY`
- `HEALTH_CHECK_SECRET_KEY`
- `POSTGRES_PASSWORD` (if PostgreSQL is used)

Do not commit real values into source control.

## Secret Rotation Script

A helper script exists at `backend/scripts/secret_rotation.py`.

What it does:

1. Generates new random values for Django secret key, PostgreSQL password, and health check secret.
2. Updates matching keys in `backend/.env`.
3. Appends keys if missing.

Run command:

```powershell
cd backend
uv run python scripts/secret_rotation.py
```

## JWT Session Security

Current JWT settings include:

- Short access token lifetime (1 hour)
- Refresh rotation enabled
- Blacklist on rotation/logout enabled

## Hardening Suggestions

1. Move secrets to secure secret storage in production.
2. Ensure `DJANGO_DEBUG=False` outside local development.
3. Restrict `DJANGO_ALLOWED_HOSTS` and `DJANGO_CSRF_TRUSTED_ORIGINS` to trusted values.
4. Keep `HEALTH_CHECK_ALLOWED_IPS` minimal.
