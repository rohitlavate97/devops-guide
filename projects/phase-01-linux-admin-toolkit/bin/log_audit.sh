#!/usr/bin/env bash
# log_audit.sh — Summarize security & kernel anomalies from journalctl or a plain auth log file
set -Eeuo pipefail
IFS=$'\n\t'

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=../lib/common.sh
source "${SCRIPT_DIR}/../lib/common.sh"

LOG_AUDIT_SINCE="1 hour ago"

usage() {
  cat <<'EOF'
Usage: log_audit.sh [--since "<window>"] [--log-file <path>] [--json] [-h]
Counts SSH auth failures, invalid users, sudo failures, OOM killer events,
and systemd unit failures.
EOF
}

count_pattern() {
  local file="$1"
  local regex="$2"
  grep -Ec "${regex}" "${file}" || true
}

TMP_LOG=""
cleanup_tmp() {
  if [[ -n "${TMP_LOG:-}" && -f "${TMP_LOG}" ]]; then
    rm -f -- "${TMP_LOG}"
  fi
}

main() {
  local log_file=""
  while (( $# > 0 )); do
    case "$1" in
      --since)
        [[ $# -ge 2 ]] || { log_error "--since requires a window string"; return "${EXIT_ERROR}"; }
        LOG_AUDIT_SINCE="$2"; shift 2 ;;
      --log-file)
        [[ $# -ge 2 ]] || { log_error "--log-file requires a path"; return "${EXIT_ERROR}"; }
        log_file="$2"; shift 2 ;;
      --json) NEXUS_OUTPUT_FORMAT="json"; shift ;;
      -h|--help) usage; return "${EXIT_OK}" ;;
      *) log_error "Unknown argument: $1"; usage >&2; return "${EXIT_ERROR}" ;;
    esac
  done

  trap cleanup_tmp EXIT

  local src=""
  if [[ -n "${log_file}" ]]; then
    if [[ ! -r "${log_file}" ]]; then
      log_error "Log file not readable: ${log_file}"
      return "${EXIT_ERROR}"
    fi
    src="${log_file}"
    TMP_LOG="$(mktemp)"
    cat -- "${log_file}" > "${TMP_LOG}"
  else
    require_cmd journalctl
    src="journalctl:${LOG_AUDIT_SINCE}"
    TMP_LOG="$(mktemp)"
    journalctl --since "${LOG_AUDIT_SINCE}" --no-pager -o short-iso > "${TMP_LOG}" 2>/dev/null || true
  fi

  local ssh_failed invalid_user sudo_denied oom_events svc_failed
  ssh_failed="$(count_pattern "${TMP_LOG}" 'Failed password|authentication failure')"
  invalid_user="$(count_pattern "${TMP_LOG}" 'Invalid user ')"
  sudo_denied="$(count_pattern "${TMP_LOG}" 'NOT in sudoers|authentication failure.*sudo')"
  oom_events="$(count_pattern "${TMP_LOG}" 'Out of memory:|Killed process [0-9]+')"
  svc_failed="$(count_pattern "${TMP_LOG}" 'Failed with result|Entered failed state')"

  local rc=0
  if (( oom_events > 0 || svc_failed > 0 )); then
    rc="${EXIT_CRIT}"
  elif (( ssh_failed >= 10 || invalid_user >= 5 || sudo_denied > 0 )); then
    rc="${EXIT_WARN}"
  fi

  if [[ "${NEXUS_OUTPUT_FORMAT}" == "json" ]]; then
    printf '{"ts":"%s","source":"%s","exit_code":%d,"counts":{"ssh_failed":%d,"invalid_user":%d,"sudo_denied":%d,"oom_events":%d,"service_failed":%d}}\n' \
      "$(timestamp_utc)" "$(json_escape "${src}")" "${rc}" \
      "${ssh_failed}" "${invalid_user}" "${sudo_denied}" "${oom_events}" "${svc_failed}"
  else
    printf '=== NexusOps Log Audit (%s) ===\n' "${src}"
    printf '  SSH auth failures : %d\n' "${ssh_failed}"
    printf '  SSH invalid users : %d\n' "${invalid_user}"
    printf '  sudo denials      : %d\n' "${sudo_denied}"
    printf '  OOM killer events : %d\n' "${oom_events}"
    printf '  Service failures  : %d\n' "${svc_failed}"
    printf 'OVERALL             : exit %d\n' "${rc}"
  fi
  return "${rc}"
}

main "$@"
