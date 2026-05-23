# Frontend Status

## Current State

The `frontend/` folder exists but is currently empty.

## Intended Role

Frontend is expected to become the React client for SBMA and consume backend APIs from `backend/`.

## Suggested Initial Scaffold

1. Create React app scaffold in `frontend/`.
2. Add environment file with backend base URL.
3. Implement auth flow against:
   - `/api/v1/auth/token/`
   - `/api/v1/auth/token/refresh/`
   - `/api/v1/auth/logout/`
4. Add health check view for operator diagnostics.

## Integration Notes

- Backend example env already includes `CORS_ALLOWED_ORIGINS=http://localhost:3000`.
- Keep frontend dev server origin aligned with backend CORS settings.
