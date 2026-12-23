#!/usr/bin/env bash
# bundle_diag.sh — Collect redacted, mode-0600 diagnostic bundle for incident triage
set -Eeuo pipefail
IFS=$'\n\t'

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=../lib/common.sh
source "${SCRIPT_DIR}/../lib/common.sh"

DIAG_OUT_DIR="/var/lib/nexus-toolkit/diag"

usage() {
  cat <<'EOF'
Usage: bundle_diag.sh [--out-dir <dir>] [-h]
Creates a timestamped .tar.gz incident snapshot (mode 0600) with basic
secret redaction applied to text logs and config audits.
EOF
}

redact_stream() {
  sed -E \
    -e 's/((password|passwd|secret|token|api[_-]?key|authorization)[[:space:]]*[:=][[:space:]]*)[^[:space:]"]+/\1[REDACTED]/Ig' \
    -e 's/(AKIA[0-9A-Z]{16})/[REDACTED_AWS_KEY]/g' \
    -e 's/(Bearer[[:space:]]+)[A-Za-z0-9._-]+/\1[REDACTED_BEARER]/Ig'
}

capture() {
  local dest="$1"; shift
  {
    printf '# Command: %s\n# Captured: %s\n\n' "$*" "$(timestamp_utc)"
    "$@" 2>&1 || printf '\n[exit=%d]\n' "$?"
  } | redact_stream > "${dest}"
}

WORK_DIR=""
cleanup_work() {
  if [[ -n "${WORK_DIR:-}" && -d "${WORK_DIR}" ]]; then
    rm -rf -- "${WORK_DIR}"
  fi
}

main() {
  while (( $# > 0 )); do
    case "$1" in
      --out-dir) [[ $# -ge 2 ]] || return "${EXIT_ERROR}"; DIAG_OUT_DIR="$2"; shift 2 ;;
      -h|--help) usage; return "${EXIT_OK}" ;;
      *) log_error "Unknown argument: $1"; usage >&2; return "${EXIT_ERROR}" ;;
    esac
  done

  umask 0077
  mkdir -p -- "${DIAG_OUT_DIR}"
  local host stamp archive
  WORK_DIR="$(mktemp -d)"
  trap cleanup_work EXIT

  host="$(hostname 2>/dev/null || printf 'host')"
  stamp="$(date -u +'%Y%m%dT%H%M%SZ')"
  local bundle_root="${WORK_DIR}/diag-${host}-${stamp}"
  mkdir -p -- "${bundle_root}"

  capture "${bundle_root}/01_os_kernel.txt" bash -c 'cat /etc/os-release 2>/dev/null; echo "---"; uname -a'
  capture "${bundle_root}/02_uptime_cpu.txt" bash -c 'uptime; echo "---"; nproc 2>/dev/null || true; vmstat 1 2 2>/dev/null || true'
  capture "${bundle_root}/03_memory_pressure.txt" bash -c 'free -h 2>/dev/null || cat /proc/meminfo 2>/dev/null; echo "---"; cat /proc/pressure/memory 2>/dev/null || true'
  capture "${bundle_root}/04_disk_inodes.txt" bash -c 'df -hT 2>/dev/null || df -P; echo "---"; df -ih 2>/dev/null || df -Pi; echo "---"; lsblk 2>/dev/null || true'
  have_cmd ss && capture "${bundle_root}/05_sockets.txt" ss -tlnp
  if have_cmd systemctl; then
    capture "${bundle_root}/06_systemd_failed.txt" systemctl --failed --no-pager
    capture "${bundle_root}/07_timers.txt" systemctl list-timers --all --no-pager
  fi
  have_cmd journalctl && capture "${bundle_root}/08_journal_errors.txt" journalctl -p warning --since "2 hours ago" --no-pager -n 200
  have_cmd dmesg && capture "${bundle_root}/09_dmesg.txt" dmesg -T --level=err,warn
  have_cmd timedatectl && capture "${bundle_root}/10_time_sync.txt" timedatectl status
  capture "${bundle_root}/11_syshealth.json" "${SCRIPT_DIR}/syshealth.sh" --json
  capture "${bundle_root}/12_disk_guard.json" "${SCRIPT_DIR}/disk_guard.sh" --json

  archive="${DIAG_OUT_DIR}/nexus-diag-${host}-${stamp}.tar.gz"
  tar -czf "${archive}" -C "${WORK_DIR}" "diag-${host}-${stamp}"
  chmod 0600 "${archive}"
  log_info "Created redacted diagnostic bundle: ${archive}"
  printf '%s\n' "${archive}"
  return "${EXIT_OK}"
}

main "$@"
