#!/usr/bin/env bash
# run_maintenance.sh — Orchestrates Phase 01 health check + Phase 04 verified backup & API probes
# Uses flock (no overlap), timeout (no hang), and optional Dead-Man's Switch heartbeat ping!
set -Eeuo pipefail
IFS=$'\n\t'

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd -- "${SCRIPT_DIR}/.." && pwd)"
CONFIG_FILE="${1:-${PROJECT_ROOT}/config/maintenance.toml}"
LOCK_FILE="${LOCK_FILE:-/run/lock/nexus-maint.lock}"
HEARTBEAT_URL="${HEARTBEAT_URL:-}"
DRY_RUN="${DRY_RUN:-0}"

if command -v flock >/dev/null 2>&1 && [[ -d "$(dirname -- "${LOCK_FILE}")" ]]; then
  exec 9>"${LOCK_FILE}"
  if ! flock -n 9; then
    printf '{"level":"INFO","msg":"maintenance already running — skipping overlap"}\n' >&2
    exit 0
  fi
fi

extra_args=()
(( DRY_RUN == 1 )) && extra_args+=(--dry-run)

PYTHON_BIN="python3"
command -v python3 >/dev/null 2>&1 || PYTHON_BIN="python"

PYTHONPATH="${PROJECT_ROOT}" timeout --signal=TERM --kill-after=15s 300s \
  "${PYTHON_BIN}" -m nexus_maint.cli backup --config "${CONFIG_FILE}" "${extra_args[@]}"

PYTHONPATH="${PROJECT_ROOT}" timeout --signal=TERM --kill-after=10s 120s \
  "${PYTHON_BIN}" -m nexus_maint.cli probe --config "${CONFIG_FILE}"

# Dead-Man's Switch ping ONLY when both backup & probes exit 0!
if [[ -n "${HEARTBEAT_URL}" && "${DRY_RUN}" == "0" ]]; then
  curl -fsS --max-time 5 "${HEARTBEAT_URL}" >/dev/null
fi
