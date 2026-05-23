# Backend Deployment Notes

## Current Container File

A Dockerfile exists at `backend/Dockerfile` and is currently oriented toward development execution (`django runserver`).

## Current Exposed Ports

- `8000` (backend app)
- `5432` (database)
- `3000` (frontend)

## Build And Run (Current)

```powershell
cd backend
docker build -t sbma-backend .
docker run --env-file .env -p 8000:8000 sbma-backend
```

## Production Follow-Up Tasks

1. Replace development server command with production WSGI/ASGI server setup.
2. Remove unnecessary exposed ports from backend image.
3. Add dedicated container orchestration manifests.
4. Add health checks and resource limits.
5. Add CI pipeline for image build and vulnerability scanning.
