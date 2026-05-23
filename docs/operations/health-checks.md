# Health Checks

## Protected Endpoints

- `/health`
- `/health/`
- `/api/v1/health`
- `/api/v1/health/`

## Access Controls

Health checks are protected by two controls:

1. Request header key: `X-Health-Check-Key`
2. Source IP allowlist (`HEALTH_CHECK_ALLOWED_IPS`)

If validation fails, endpoint returns `404`.

## Local Validation Example

```powershell
$env:HEALTH_CHECK_SECRET_KEY="your_health_check_secret_key"
curl -H "X-Health-Check-Key: $env:HEALTH_CHECK_SECRET_KEY" http://localhost:8000/health/
```

## Proxy Considerations

Set `HEALTH_CHECK_TRUST_X_FORWARDED_FOR=True` only when behind a trusted proxy/load balancer.
