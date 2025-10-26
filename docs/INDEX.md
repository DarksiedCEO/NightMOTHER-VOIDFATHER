# NightMOTHER + VoidFATHER
- API
- Agents
- Orchestration

## Endpoints
- GET /livez
- GET /v1/healthz
- GET /v1/ping
- GET /v1/metrics
- GET /v1/audit/tail
- GET /v1/agents/catalog
- GET /v1/agents/list?family=...
- GET /v1/agents/info?family=...&name=...
- GET /v1/agents/validate?family=...&name=...
- POST /v1/agents/run

## Security
- token_guard (auth)
- rate_limit_guard (RPS window)
- policy.check (ABAC)
- drift_firewall (stub)

## Docs
- See OpenAPI at /docs

- /v1/docs/index (manifest)

- /v1/uptime
- /v1/flags
- /v1/echo
- /v1/agents/tree
- /v1/secure/profile
- /v1/text/len

- /v1/hash
- /v1/uuid
- /v1/echo/headers
- /v1/metrics/keys
- /v1/audit/search
- /v1/agents/page

- /v1/agents/exists, /v1/agents/prompts/upsert, /v1/agents/scripts/upsert, /v1/agents/delete, /v1/agents/rename, /v1/agents/export
- /v1/fs/read, /v1/obs/ids

- /v1/system/info
- /v1/agents/stats
- /v1/secure/echo/headers
- /v1/audit/paths
- /v1/flags/set
- /v1/metrics/incr
- /v1/diag/routes

- /v1/health/components
- /v1/cache/*
- /v1/security/token/introspect
- /v1/math/sum
- /v1/agents/first-last, /v1/agents/verify

- /v1/cache/put,/v1/cache/get,/v1/cache/clear
- /v1/text/upper
- /v1/agents/missing
