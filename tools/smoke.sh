#!/usr/bin/env bash
set -euo pipefail
curl -sf http://localhost:8000/livez >/dev/null
curl -sf http://localhost:8000/v1/healthz >/dev/null
echo ok
