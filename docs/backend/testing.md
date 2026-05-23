# Backend Testing

## Current Test Layout

`backend/tests/`

- `unit/`
- `integration/`
- `smoke/`
- `fixtures/`

These folders currently exist as placeholders and should be populated with real test modules.

## Run Tests

```powershell
cd backend
uv run pytest
```

## Coverage

Pytest is configured to collect coverage for the backend package.

From `pyproject.toml`:

- `addopts = "--cov=backend --cov-report=term-missing"`

## Recommended First Tests

1. Auth token issue/refresh/logout happy path and invalid token path.
2. Health endpoint rejects missing/invalid key.
3. Health endpoint rejects non-allowlisted IP.
4. Settings validation behavior for malformed env values.
