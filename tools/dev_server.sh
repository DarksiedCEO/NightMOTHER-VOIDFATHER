#!/usr/bin/env bash
set -euo pipefail
export API_TOKEN=${API_TOKEN:-dev-token}
python apps/api/src/run.py
