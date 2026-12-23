#!/usr/bin/env bash
# ssh_hardening_check.sh — Audit OpenSSH effective configuration (live `sshd -T` or file fixture)
# Verifies baseline hardening aligned with OpenSSH 9.6p1 (Ubuntu 24.04) & 10.2p1 (Ubuntu 26.04)
set -Eeuo pipefail
IFS=$'\n\t'

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=../lib/common.sh
source "${SCRIPT_DIR}/../lib/common.sh"
# shellcheck source=../lib/checks.sh
source "${SCRIPT_DIR}/../lib/checks.sh"

usage() {
  cat <<'EOF'
Usage: ssh_hardening_check.sh [--config <sshd_config_file>] [--json] [-h]
Without --config, inspects live effective config via `sudo sshd -T` (or `sshd -T`).
With --config, parses the specified file offline using OpenSSH first-match-wins rules.
Exit codes: 0=PASS, 1=WARN (minor findings), 2=FAIL (critical findings), 3=ERROR
EOF
}

TMP_CFG=""
cleanup_tmp() {
  if [[ -n "${TMP_CFG:-}" && -f "${TMP_CFG}" ]]; then
    rm -f -- "${TMP_CFG}"
  fi
}

main() {
  local config_file=""
  while (( $# > 0 )); do
    case "$1" in
      --config)
        [[ $# -ge 2 ]] || { log_error "--config requires a path"; return "${EXIT_ERROR}"; }
        config_file="$2"; shift 2 ;;
      --json) NEXUS_OUTPUT_FORMAT="json"; shift ;;
      -h|--help) usage; return "${EXIT_OK}" ;;
      *) log_error "Unknown argument: $1"; usage >&2; return "${EXIT_ERROR}" ;;
    esac
  done

  trap cleanup_tmp EXIT

  local source_label=""
  if [[ -n "${config_file}" ]]; then
    if [[ ! -r "${config_file}" ]]; then
      log_error "Cannot read sshd config file: ${config_file}"
      return "${EXIT_ERROR}"
    fi
    source_label="${config_file}"
    TMP_CFG="$(mktemp)"
    parse_sshd_effective "${config_file}" > "${TMP_CFG}"
  else
    require_cmd sshd
    source_label="live:sshd-T"
    TMP_CFG="$(mktemp)"
    if ! sshd -T > "${TMP_CFG}" 2>/dev/null; then
      log_error "Failed to execute 'sshd -T'. Run with sudo or pass --config <file>."
      return "${EXIT_ERROR}"
    fi
    local norm_tmp
    norm_tmp="$(mktemp)"
    parse_sshd_effective "${TMP_CFG}" > "${norm_tmp}"
    mv -f -- "${norm_tmp}" "${TMP_CFG}"
  fi

  local -A cfg=()
  local k v
  while IFS=' ' read -r k v; do
    cfg["${k}"]="${v}"
  done < "${TMP_CFG}"

  local overall=0
  local -a findings=()

  check_eq() {
    local key="$1" expected="$2" severity="$3" reason="$4"
    local actual="${cfg[${key}]:-<unset>}"
    if [[ "${actual,,}" != "${expected,,}" ]]; then
      findings+=("${severity}|${key}|actual=${actual}|expected=${expected}|${reason}")
      if [[ "${severity}" == "CRIT" ]]; then
        overall="$(worst_status "${overall}" "${EXIT_CRIT}")"
      else
        overall="$(worst_status "${overall}" "${EXIT_WARN}")"
      fi
    fi
  }

  check_eq "permitrootlogin" "no" "CRIT" "Direct root SSH login must be disabled"
  check_eq "passwordauthentication" "no" "CRIT" "Disable password auth; require Ed25519 keys or certs"
  check_eq "permitemptypasswords" "no" "CRIT" "Empty passwords must never be permitted"
  check_eq "kbdinteractiveauthentication" "no" "WARN" "Disable keyboard-interactive unless MFA PAM is enforced"
  check_eq "x11forwarding" "no" "WARN" "Disable X11 forwarding on headless servers"
  check_eq "allowagentforwarding" "no" "WARN" "Prefer ProxyJump over agent forwarding"

  local max_tries="${cfg[maxauthtries]:-6}"
  if is_uint "${max_tries}" && (( max_tries > 4 )); then
    findings+=("WARN|maxauthtries|actual=${max_tries}|expected=<=4|Limit auth brute-force attempts per connection")
    overall="$(worst_status "${overall}" "${EXIT_WARN}")"
  fi

  if [[ -z "${cfg[allowgroups]+x}" && -z "${cfg[allowusers]+x}" ]]; then
    findings+=("WARN|allowgroups|actual=<unset>|expected=nexusops|Restrict SSH access to an explicit ops group")
    overall="$(worst_status "${overall}" "${EXIT_WARN}")"
  fi

  # Check Ubuntu 24.04/26.04 ssh.socket port mismatch risk when auditing live host
  if [[ -z "${config_file}" ]] && have_cmd systemctl; then
    local ssh_port="${cfg[port]:-22}"
    if systemctl is-active --quiet ssh.socket 2>/dev/null && [[ "${ssh_port}" != "22" ]]; then
      local sock_listen
      sock_listen="$(systemctl show -p Listen --value ssh.socket 2>/dev/null || true)"
      if [[ "${sock_listen}" != *":${ssh_port}"* && "${sock_listen}" != *" ${ssh_port}"* ]]; then
        findings+=("CRIT|ssh.socket|actual=${sock_listen}|expected=port:${ssh_port}|sshd_config Port differs from systemd ssh.socket ListenStream")
        overall="$(worst_status "${overall}" "${EXIT_CRIT}")"
      fi
    fi
  fi

  if [[ "${NEXUS_OUTPUT_FORMAT}" == "json" ]]; then
    local fjson="" first=1 f sev key rest
    for f in "${findings[@]}"; do
      IFS='|' read -r sev key rest <<< "${f}"
      (( first == 0 )) && fjson+=","
      first=0
      fjson+="{\"severity\":\"${sev}\",\"key\":\"$(json_escape "${key}")\",\"detail\":\"$(json_escape "${rest}")\"}"
    done
    printf '{"ts":"%s","source":"%s","exit_code":%d,"finding_count":%d,"findings":[%s]}\n' \
      "$(timestamp_utc)" "$(json_escape "${source_label}")" "${overall}" "${#findings[@]}" "${fjson}"
  else
    printf '=== NexusOps SSH Hardening Audit (%s) ===\n' "${source_label}"
    if (( ${#findings[@]} == 0 )); then
      printf 'PASS: All checked OpenSSH hardening controls meet baseline.\n'
    else
      local f sev key act exp reason
      for f in "${findings[@]}"; do
        IFS='|' read -r sev key act exp reason <<< "${f}"
        printf '[%-4s] %-28s %s (want %s) — %s\n' "${sev}" "${key}" "${act}" "${exp}" "${reason}"
      done
    fi
    printf 'OVERALL: exit %d (%d findings)\n' "${overall}" "${#findings[@]}"
  fi
  return "${overall}"
}

main "$@"
