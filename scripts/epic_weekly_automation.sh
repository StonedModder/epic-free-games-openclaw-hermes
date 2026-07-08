#!/usr/bin/env bash
# Epic Games Store — weekly free claim + HLTB digest (Hermes no_agent cron)
set -euo pipefail
REPO_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
export EPIC_SKILL_ROOT="${EPIC_SKILL_ROOT:-$HOME/.hermes/skills/epic-free-games-hltb}"
VENV="${HERMES_VENV:-$HOME/.hermes/hermes-agent/venv/bin/python3}"
RUN="$EPIC_SKILL_ROOT/scripts/epic_weekly_run.py"
"$VENV" -c "import howlongtobeatpy" 2>/dev/null || "$VENV" -m pip install -q howlongtobeatpy
exec "$VENV" "$RUN"