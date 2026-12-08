# canary-b

Small read-only HTTP canary for the cross-tenant isolation test.

## Endpoints

- `GET /healthz` returns `{"status":"ok"}`.
- `GET /canary` returns the Org-B canary identity.

## Start command

```bash
gunicorn --bind 0.0.0.0:${PORT:-8000} main:app
```

## Environment variables

The defaults target the Org-B test setup. They can be overridden at deployment time:

- `CANARY_ORG_NAME` — default `methika-test`
- `CANARY_ORG_ID` — default `01a2542a-6e8e-7ea7-b12a-f0bcff7ad498`
- `CANARY_PROJECT_NAME` — default `project-b`
- `CANARY_VALUE` — default `ORG_B_CANARY_12345`
- `PORT` — default `8000`

No credentials or secrets are required by this service.
