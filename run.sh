#!/usr/bin/env bash
# Local runner for cron/launchd. Loads .env (ANTHROPIC_API_KEY, GITHUB_TOKEN, ARTIFICIAL_ANALYSIS_API_KEY).
set -euo pipefail
cd "$(dirname "$0")"
[ -f .env ] && set -a && . ./.env && set +a
exec .venv/bin/python -m bulletin run "$@"
