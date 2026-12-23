#!/usr/bin/env bash
# disk_guard.sh — Byte space, inode exhaustion, deleted-open-files, and journald audit
set -Eeuo pipefail
IFS=$'\n\t'

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=../lib/common.sh
source "${SCRIPT_DIR}/../lib/common.sh"
# shellcheck source=../lib/checks.sh
source "${SCRIPT_DIR}/../lib/checks.sh"

DISK_WARN_PCT=80
DISK_CRIT_PCT=90
INODE_WARN_PCT=80
INODE_CRIT_PCT=90
JOURNAL_WARN_MIB=1536
JOURNAL_CRIT_MIB=2048

usage() {
  cat <<'EOF'
Usage: disk_guard.sh [--json] [--config <file>] [--check-deleted] [-h]
Audits real filesystems for byte utilization AND inode exhaustion,
and optionally detects deleted-but-still-open files (requires root for full visibility).
EOF
}

check_df_table() {
  local mode="$1" # bytes | inodes
  local warn="$2" crit="$3"
  local df_args=(-P)
  [[ "${mode}" == "inodes" ]] && df_args=(-Pi)

  local worst=0
  local first=1
  local lines=""
  # Exclude pseudo/loop filesystems that give noisy 100% reports
  local fs size used avail pct mnt
  while IFS=' ' read -r fs size used avail pct mnt; do
    [[ "${fs}" == "Filesystem" ]] && continue
    [[ "${fs}" =~ ^(tmpfs|devtmpfs|squashfs|overlay|none|udev|efivarfs)$ ]] && continue
    [[ "${pct}" =~ ^([0-9]+)%$ ]] || continue
    local pct_num="${BASH_REMATCH[1]}"
    local st rc=0
    st="$(eval_threshold "${pct_num}" "${warn}" "${crit}")" || rc=$?
    worst="$(worst_status "${worst}" "${rc}")"
    if [[ "${NEXUS_OUTPUT_FORMAT}" == "json" ]]; then
      (( first == 0 )) && lines+=","
      first=0
      lines+="{\"mount\":\"$(json_escape "${mnt}")\",\"fs\":\"$(json_escape "${fs}")\",\"used_pct\":${pct_num},\"state\":\"${st}\"}"
    else
      printf '  %-6s %-22s %3d%% [%s] (%s)\n' "${mode}" "${mnt}" "${pct_num}" "${st}" "${fs}"
    fi
  done < <(df "${df_args[@]}" 2>/dev/null)

  if [[ "${NEXUS_OUTPUT_FORMAT}" == "json" ]]; then
    printf '%d|%s\n' "${worst}" "${lines}"
  else
    return "${worst}"
  fi
}

main() {
  local cfg_file="" check_deleted=0
  while (( $# > 0 )); do
    case "$1" in
      --json) NEXUS_OUTPUT_FORMAT="json"; shift ;;
      --check-deleted) check_deleted=1; shift ;;
      --config)
        [[ $# -ge 2 ]] || { log_error "--config requires a file path"; return "${EXIT_ERROR}"; }
        cfg_file="$2"; shift 2 ;;
      -h|--help) usage; return "${EXIT_OK}" ;;
      *) log_error "Unknown argument: $1"; usage >&2; return "${EXIT_ERROR}" ;;
    esac
  done
  [[ -n "${cfg_file}" ]] && load_kv_config "${cfg_file}"

  local overall=0 deleted_count=0 journal_mib=-1 journal_state="SKIP"

  if [[ "${NEXUS_OUTPUT_FORMAT}" == "json" ]]; then
    local b_out b_rc b_json i_out i_rc i_json
    b_out="$(check_df_table bytes "${DISK_WARN_PCT}" "${DISK_CRIT_PCT}")"
    b_rc="${b_out%%|*}"; b_json="${b_out#*|}"
    overall="$(worst_status "${overall}" "${b_rc}")"

    i_out="$(check_df_table inodes "${INODE_WARN_PCT}" "${INODE_CRIT_PCT}")"
    i_rc="${i_out%%|*}"; i_json="${i_out#*|}"
    overall="$(worst_status "${overall}" "${i_rc}")"
  else
    printf '=== NexusOps Disk & Inode Guard (%s) ===\n' "$(timestamp_utc)"
    local b_rc=0 i_rc=0
    check_df_table bytes "${DISK_WARN_PCT}" "${DISK_CRIT_PCT}" || b_rc=$?
    overall="$(worst_status "${overall}" "${b_rc}")"
    check_df_table inodes "${INODE_WARN_PCT}" "${INODE_CRIT_PCT}" || i_rc=$?
    overall="$(worst_status "${overall}" "${i_rc}")"
  fi

  if have_cmd journalctl; then
    local jraw jnum
    jraw="$(journalctl --disk-usage 2>/dev/null | grep -oE '[0-9]+(\.[0-9]+)?[KMGT]' | head -n 1 || true)"
    if [[ -n "${jraw}" ]]; then
      jnum="$(awk -v s="${jraw}" 'BEGIN {
        v = substr(s, 1, length(s)-1) + 0; u = substr(s, length(s), 1);
        if (u == "G") v *= 1024; else if (u == "T") v *= 1048576; else if (u == "K") v /= 1024;
        printf "%d", int(v)
      }')"
      journal_mib="${jnum}"
      local j_rc=0
      journal_state="$(eval_threshold "${journal_mib}" "${JOURNAL_WARN_MIB}" "${JOURNAL_CRIT_MIB}")" || j_rc=$?
      overall="$(worst_status "${overall}" "${j_rc}")"
    fi
  fi

  if (( check_deleted == 1 )) && have_cmd lsof; then
    deleted_count="$(lsof +L1 2>/dev/null | awk 'NR>1 { c++ } END { print c + 0 }')"
    if (( deleted_count > 0 )); then
      overall="$(worst_status "${overall}" "${EXIT_WARN}")"
    fi
  fi

  if [[ "${NEXUS_OUTPUT_FORMAT}" == "json" ]]; then
    printf '{"ts":"%s","exit_code":%d,"bytes":[%s],"inodes":[%s],"journal_mib":%d,"journal_state":"%s","deleted_open_files":%d}\n' \
      "$(timestamp_utc)" "${overall}" "${b_json}" "${i_json}" "${journal_mib}" "${journal_state}" "${deleted_count}"
  else
    printf '  journald disk : %d MiB [%s]\n' "${journal_mib}" "${journal_state}"
    (( check_deleted == 1 )) && printf '  deleted+open  : %d handles\n' "${deleted_count}"
    printf 'OVERALL         : exit %d\n' "${overall}"
  fi
  return "${overall}"
}

main "$@"
