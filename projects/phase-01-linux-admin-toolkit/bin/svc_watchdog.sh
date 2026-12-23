#!/usr/bin/env bash
# svc_watchdog.sh — Verify critical systemd units, auto-recover safely with bounded retries
set -Eeuo pipefail
IFS=$'\n\t'

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=../lib/common.sh
source "${SCRIPT_DIR}/../lib/common.sh"

WATCH_SERVICES="ssh.socket,chronyd,systemd-journald"
MAX_RESTARTS=2
RESTART_COOLDOWN_SEC=5

usage() {
  cat <<'EOF'
Usage: svc_watchdog.sh [--services "svc1,svc2"] [--config <file>] [--dry-run] [--json] [-h]
Checks whether each systemd unit is active. Inactive/failed units are restarted up to
MAX_RESTARTS times with RESTART_COOLDOWN_SEC delay.
Exit codes: 0=all active, 1=recovered via restart, 2=one or more units still down, 3=error
EOF
}

main() {
  local cfg_file="" dry_run=0 override_svcs=""
  while (( $# > 0 )); do
    case "$1" in
      --services) [[ $# -ge 2 ]] || return "${EXIT_ERROR}"; override_svcs="$2"; shift 2 ;;
      --config)   [[ $# -ge 2 ]] || return "${EXIT_ERROR}"; cfg_file="$2"; shift 2 ;;
      --dry-run)  dry_run=1; shift ;;
      --json)     NEXUS_OUTPUT_FORMAT="json"; shift ;;
      -h|--help)  usage; return "${EXIT_OK}" ;;
      *) log_error "Unknown argument: $1"; usage >&2; return "${EXIT_ERROR}" ;;
    esac
  done

  [[ -n "${cfg_file}" ]] && load_kv_config "${cfg_file}"
  [[ -n "${override_svcs}" ]] && WATCH_SERVICES="${override_svcs}"

  require_cmd systemctl
  if (( dry_run == 0 )); then
    require_root
  fi

  local -a services=()
  IFS=',' read -r -a services <<< "${WATCH_SERVICES}"
  # Restore default IFS for rest of script
  IFS=$'\n\t'

  local overall=0 results_json="" first=1
  local raw_svc svc state action attempt
  for raw_svc in "${services[@]}"; do
    # Trim whitespace around unit names
    svc="${raw_svc#"${raw_svc%%[![:space:]]*}"}"
    svc="${svc%"${svc##*[![:space:]]}"}"
    [[ -z "${svc}" ]] && continue

    if systemctl is-active --quiet "${svc}" 2>/dev/null; then
      state="active"; action="none"
    elif (( dry_run == 1 )); then
      state="inactive"; action="would_restart"
      overall="$(worst_status "${overall}" "${EXIT_CRIT}")"
    else
      state="inactive"; action="restart_failed"
      for (( attempt = 1; attempt <= MAX_RESTARTS; attempt++ )); do
        log_warn "Unit '${svc}' is inactive; restart attempt ${attempt}/${MAX_RESTARTS}."
        systemctl restart "${svc}" || true
        sleep "${RESTART_COOLDOWN_SEC}"
        if systemctl is-active --quiet "${svc}" 2>/dev/null; then
          state="active"; action="restarted_attempt_${attempt}"
          overall="$(worst_status "${overall}" "${EXIT_WARN}")"
          break
        fi
      done
      if [[ "${state}" != "active" ]]; then
        log_error "Unit '${svc}' FAILED to recover after ${MAX_RESTARTS} attempts."
        overall="$(worst_status "${overall}" "${EXIT_CRIT}")"
      fi
    fi

    if [[ "${NEXUS_OUTPUT_FORMAT}" == "json" ]]; then
      (( first == 0 )) && results_json+=","
      first=0
      results_json+="{\"unit\":\"$(json_escape "${svc}")\",\"state\":\"${state}\",\"action\":\"${action}\"}"
    else
      printf '%-28s state=%-10s action=%s\n' "${svc}" "${state}" "${action}"
    fi
  done

  if [[ "${NEXUS_OUTPUT_FORMAT}" == "json" ]]; then
    printf '{"ts":"%s","dry_run":%d,"exit_code":%d,"units":[%s]}\n' \
      "$(timestamp_utc)" "${dry_run}" "${overall}" "${results_json}"
  fi
  return "${overall}"
}

main "$@"
