# Backend Setup And Run

## Requirements

- Python 3.13+
- uv package manager

## Initial Setup

From repository root:

```powershell
cd backend
copy .env.example .env
```

Edit `.env` and set secure values for:

- `DJANGO_SECRET_KEY`
- `HEALTH_CHECK_SECRET_KEY`
- `DJANGO_ALLOWED_HOSTS`
- `DJANGO_CSRF_TRUSTED_ORIGINS`

## Install Dependencies

```powershell
cd backend
uv sync
```

## Database And Startup

```powershell
cd backend
uv run python manage.py migrate
uv run django runserver 0.0.0.0:8000
```

## Common Useful Commands

```powershell
cd backend
uv run python manage.py createsuperuser
uv run pytest
uv run black .
uv run bandit -r .
```

## Notes

- Default local DB uses sqlite (`db.sqlite3`) unless `DATABASE_URL` points to PostgreSQL.
- The backend Dockerfile exists but still uses a development server command.
