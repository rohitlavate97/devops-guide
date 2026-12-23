#!/usr/bin/env bash
# syshealth.sh — Host health probe for Linux compute nodes (Ubuntu 24.04/26.04, Debian 13, RHEL 10)
# Exit codes: 0=OK, 1=WARN, 2=CRIT, 3=ERROR
set -Eeuo pipefail
IFS=$'\n\t'

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=../lib/common.sh
source "${SCRIPT_DIR}/../lib/common.sh"
# shellcheck source=../lib/checks.sh
source "${SCRIPT_DIR}/../lib/checks.sh"

# Default thresholds (overridden by --config)
MEM_WARN_PCT=80
MEM_CRIT_PCT=90
SWAP_WARN_PCT=50
SWAP_CRIT_PCT=80
DISK_WARN_PCT=80
DISK_CRIT_PCT=90
LOAD_PER_CORE_WARN_X100=150
LOAD_PER_CORE_CRIT_X100=250

usage() {
  cat <<'EOF'
Usage: syshealth.sh [--json] [--quiet] [--config <file>] [-h]
Checks CPU load/vCPU ratio, available memory, swap usage, root disk usage,
failed systemd units, and UTC clock synchronization.
Exit codes: 0=OK, 1=WARN, 2=CRIT, 3=ERROR
EOF
}

check_mem_available_pct() {
  if [[ -r /proc/meminfo ]]; then
    local mem_total=0 mem_avail=-1 mem_free=0 swap_total=0 swap_free=0 key val _
    while IFS=' ' read -r key val _; do
      case "${key}" in
        MemTotal:)     mem_total="${val}" ;;
        MemAvailable:) mem_avail="${val}" ;;
        MemFree:)      mem_free="${val}" ;;
        SwapTotal:)    swap_total="${val}" ;;
        SwapFree:)     swap_free="${val}" ;;
      esac
    done < /proc/meminfo
    # Fallback to MemFree only on synthetic /proc/meminfo lacking MemAvailable (Linux 3.14+ always has it)
    (( mem_avail < 0 )) && mem_avail="${mem_free}"
    local mem_used_pct=0 swap_used_pct=0
    if (( mem_total > 0 )); then
      mem_used_pct=$(( ((mem_total - mem_avail) * 100) / mem_total ))
    fi
    if (( swap_total > 0 )); then
      swap_used_pct=$(( ((swap_total - swap_free) * 100) / swap_total ))
    fi
    printf '%d %d\n' "${mem_used_pct}" "${swap_used_pct}"
  else
    printf '0 0\n'
  fi
}

check_load_x100() {
  local cores=1 load1="0.00"
  if have_cmd nproc; then
    cores="$(nproc)"
  fi
  if [[ -r /proc/loadavg ]]; then
    IFS=' ' read -r load1 _ < /proc/loadavg
  fi
  # Convert load1 decimal (e.g., 1.42) to integer x100 using awk (portable, no bc dependency)
  awk -v l="${load1}" -v c="${cores}" 'BEGIN { printf "%s %d %d\n", l, c, int((l * 100) / (c > 0 ? c : 1)) }'
}

check_root_disk_pct() {
  # Scan fields for the percentage token so filesystems containing spaces still parse cleanly
  df -P / | awk 'NR==2 { for (i=2; i<NF; i++) if ($i ~ /^[0-9]+%$/) { sub(/%/, "", $i); print $i + 0; exit } print 0 }'
}

check_failed_units() {
  if have_cmd systemctl; then
    systemctl list-units --state=failed --no-legend --no-pager 2>/dev/null | awk 'NF > 0 { c++ } END { print c + 0 }'
  else
    printf '%s' '-1'
  fi
}

check_time_sync() {
  if have_cmd timedatectl; then
    if timedatectl show -p NTPSynchronized --value 2>/dev/null | grep -qx 'yes'; then
      printf 'yes'
    else
      printf 'no'
    fi
  else
    printf 'unknown'
  fi
}

main() {
  local cfg_file=""
  while (( $# > 0 )); do
    case "$1" in
      --json)   NEXUS_OUTPUT_FORMAT="json"; shift ;;
      --quiet)  NEXUS_QUIET="1"; shift ;;
      --config)
        [[ $# -ge 2 ]] || { log_error "--config requires a file path"; return "${EXIT_ERROR}"; }
        cfg_file="$2"; shift 2 ;;
      -h|--help) usage; return "${EXIT_OK}" ;;
      *) log_error "Unknown argument: $1"; usage >&2; return "${EXIT_ERROR}" ;;
    esac
  done

  if [[ -n "${cfg_file}" ]]; then
    load_kv_config "${cfg_file}"
  fi

  local overall=0 host os_name ts
  host="$(hostname 2>/dev/null || printf 'unknown')"
  os_name="$(detect_os_name)"
  ts="$(timestamp_utc)"

  local load1 cores load_x100 load_state load_rc=0
  IFS=' ' read -r load1 cores load_x100 < <(check_load_x100)
  load_state="$(eval_threshold "${load_x100}" "${LOAD_PER_CORE_WARN_X100}" "${LOAD_PER_CORE_CRIT_X100}")" || load_rc=$?
  overall="$(worst_status "${overall}" "${load_rc}")"

  local mem_pct swap_pct mem_state mem_rc=0 swap_state swap_rc=0
  IFS=' ' read -r mem_pct swap_pct < <(check_mem_available_pct)
  mem_state="$(eval_threshold "${mem_pct}" "${MEM_WARN_PCT}" "${MEM_CRIT_PCT}")" || mem_rc=$?
  swap_state="$(eval_threshold "${swap_pct}" "${SWAP_WARN_PCT}" "${SWAP_CRIT_PCT}")" || swap_rc=$?
  overall="$(worst_status "${overall}" "${mem_rc}")"
  overall="$(worst_status "${overall}" "${swap_rc}")"

  local disk_pct disk_state disk_rc=0
  disk_pct="$(check_root_disk_pct)"
  disk_state="$(eval_threshold "${disk_pct}" "${DISK_WARN_PCT}" "${DISK_CRIT_PCT}")" || disk_rc=$?
  overall="$(worst_status "${overall}" "${disk_rc}")"

  local failed_units failed_state="OK" failed_rc=0
  failed_units="$(check_failed_units)"
  if (( failed_units > 0 )); then
    failed_state="CRIT"; failed_rc="${EXIT_CRIT}"
  elif (( failed_units < 0 )); then
    failed_state="SKIP"
  fi
  overall="$(worst_status "${overall}" "${failed_rc}")"

  local ntp_sync ntp_state="OK" ntp_rc=0
  ntp_sync="$(check_time_sync)"
  if [[ "${ntp_sync}" == "no" ]]; then
    ntp_state="WARN"; ntp_rc="${EXIT_WARN}"
  elif [[ "${ntp_sync}" == "unknown" ]]; then
    ntp_state="SKIP"
  fi
  overall="$(worst_status "${overall}" "${ntp_rc}")"

  local overall_label="OK"
  (( overall == 1 )) && overall_label="WARN"
  (( overall >= 2 )) && overall_label="CRIT"

  if [[ "${NEXUS_OUTPUT_FORMAT}" == "json" ]]; then
    printf '{"ts":"%s","host":"%s","os":"%s","status":"%s","exit_code":%d,"checks":{"cpu_load":{"load1":"%s","cores":%d,"load_per_core_x100":%d,"state":"%s"},"memory":{"used_pct":%d,"state":"%s"},"swap":{"used_pct":%d,"state":"%s"},"disk_root":{"used_pct":%d,"state":"%s"},"systemd_failed":{"count":%d,"state":"%s"},"ntp_sync":{"value":"%s","state":"%s"}}}\n' \
      "$(json_escape "${ts}")" "$(json_escape "${host}")" "$(json_escape "${os_name}")" \
      "${overall_label}" "${overall}" \
      "${load1}" "${cores}" "${load_x100}" "${load_state}" \
      "${mem_pct}" "${mem_state}" \
      "${swap_pct}" "${swap_state}" \
      "${disk_pct}" "${disk_state}" \
      "${failed_units}" "${failed_state}" \
      "${ntp_sync}" "${ntp_state}"
  else
    printf '=== NexusOps Health Check: %s (%s) ===\n' "${host}" "${ts}"
    printf 'OS             : %s\n' "${os_name}"
    printf 'CPU Load (1m)  : %s across %d cores (x100/core=%d) [%s]\n' "${load1}" "${cores}" "${load_x100}" "${load_state}"
    printf 'Memory Used    : %d%% (based on MemAvailable) [%s]\n' "${mem_pct}" "${mem_state}"
    printf 'Swap Used      : %d%% [%s]\n' "${swap_pct}" "${swap_state}"
    printf 'Disk (/) Used  : %d%% [%s]\n' "${disk_pct}" "${disk_state}"
    printf 'Failed Units   : %d [%s]\n' "${failed_units}" "${failed_state}"
    printf 'NTP Sync       : %s [%s]\n' "${ntp_sync}" "${ntp_state}"
    printf 'OVERALL        : %s (exit %d)\n' "${overall_label}" "${overall}"
  fi

  return "${overall}"
}

main "$@"
