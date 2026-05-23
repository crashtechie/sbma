# System Overview

## High-Level Components

1. Django backend (`backend/`)
2. Planned React frontend (`frontend/`)
3. SQLite (default local development) or PostgreSQL (optional)

## Current Runtime Flow

```mermaid
flowchart LR
    Client[Client: Browser or API Caller] -->|JWT Auth Requests| API[Django API]
    API -->|Token Issue / Refresh / Logout| JWT[SimpleJWT]
    Client -->|Health Endpoint + Header Key| HC[Protected Health View]
    HC --> DB[(Database)]
    API --> DB
```

## URL Groups In Use

- Admin: `/admin/`
- Auth: `/api/v1/auth/token/`, `/api/v1/auth/token/refresh/`, `/api/v1/auth/logout/`
- Health: `/health`, `/health/`, `/api/v1/health`, `/api/v1/health/`

## Design Notes

- Health endpoints intentionally return `404` on failed key/IP checks to avoid endpoint probing clarity.
- Auth logout blacklists refresh tokens to reduce session replay risk.
- Settings enforce required environment variables and fail fast with startup logging.
