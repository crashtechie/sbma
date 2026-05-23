# Small Business Management Application (SBMA)

Version: 0.1.0

## Overview

SBMA is an all-in-one small business management platform in active early development.
The long-term goal is to support core operations such as finances, inventory, customers,
vendors, work orders, tasks, and tickets through a Django backend and React frontend.

Current state:

- Backend is implemented as a Django service foundation.
- Frontend folder exists and is planned but not scaffolded yet.
- Project documentation and planning artifacts are in place under `docs/`.

## Repository Structure

```text
.
|-- backend/
|-- frontend/
|-- docs/
|-- CHANGELOG
|-- LICENSE
`-- README.md
```

## Quick Start (Backend)

1. Move into backend directory.
2. Copy environment example.
3. Install dependencies.
4. Apply migrations.
5. Run development server.

```powershell
cd backend
copy .env.example .env
uv sync
uv run python manage.py migrate
uv run django runserver 0.0.0.0:8000
```

Local backend URL: http://localhost:8000

## Key Backend Endpoints

- Auth
	- `POST /api/v1/auth/token/`
	- `POST /api/v1/auth/token/refresh/`
	- `POST /api/v1/auth/logout/`
- Health
	- `GET /health/`
	- `GET /api/v1/health/`

## Documentation

Primary docs index:

- [docs/README.md](docs/README.md)

Useful starting points:

- [Contributor onboarding](docs/contributor-onboarding.md)
- [Project current state](docs/project/current-state.md)
- [Backend setup and run](docs/backend/setup-and-run.md)
- [Frontend implementation checklist](docs/planning/frontend-implementation-checklist.md)

## Changelog

- [CHANGELOG](CHANGELOG)

## Status And Roadmap Snapshot

- Release baseline documented at 0.1.0.
- Backend foundation is ready for incremental feature development.
- Frontend implementation is planned and documented in milestone form.

## Author

- Daniel Smith (Crashtechie)
