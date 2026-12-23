#!/usr/bin/env bash
# Shared utilities for NexusOps Linux Admin Toolkit
# Compatible with GNU Bash 5.2+ and 5.3+ (Ubuntu 24.04/26.04, Debian 13, RHEL 10)
# Guard against accidental direct execution or double-sourcing
if [[ -n "${NEXUS_COMMON_LOADED:-}" ]]; then
  return 0
fi
readonly NEXUS_COMMON_LOADED=1

# Standard monitoring exit codes (Nagios/Icinga-compatible convention)
readonly EXIT_OK=0
readonly EXIT_WARN=1
readonly EXIT_CRIT=2
readonly EXIT_ERROR=3

# Global defaults (override via config file or CLI flags)
NEXUS_OUTPUT_FORMAT="${NEXUS_OUTPUT_FORMAT:-text}"
NEXUS_QUIET="${NEXUS_QUIET:-0}"

timestamp_utc() {
  date -u +'%Y-%m-%dT%H:%M:%SZ'
}

json_escape() {
  local s="${1:-}"
  s="${s//\\/\\\\}"
  s="${s//\"/\\\"}"
  s="${s//$'\n'/\\n}"
  s="${s//$'\r'/\\r}"
  s="${s//$'\t'/\\t}"
  printf '%s' "${s}"
}

log_msg() {
  local level="${1}"
  shift
  local msg="$*"
  local caller_name
  caller_name="$(basename "${BASH_SOURCE[1]:-${0}}")"
  if [[ "${NEXUS_QUIET}" == "1" && "${level}" == "INFO" ]]; then
    return 0
  fi
  if [[ "${NEXUS_OUTPUT_FORMAT}" == "json" ]]; then
    printf '{"ts":"%s","level":"%s","tool":"%s","msg":"%s"}\n' \
      "$(timestamp_utc)" "$(json_escape "${level}")" \
      "$(json_escape "${caller_name}")" "$(json_escape "${msg}")" >&2
  else
    printf '%s [%-5s] %s: %s\n' "$(timestamp_utc)" "${level}" "${caller_name}" "${msg}" >&2
  fi
}

log_info()  { log_msg "INFO"  "$@"; }
log_warn()  { log_msg "WARN"  "$@"; }
log_error() { log_msg "ERROR" "$@"; }

have_cmd() {
  command -v "$1" >/dev/null 2>&1
}

require_cmd() {
  local cmd="$1"
  if ! have_cmd "${cmd}"; then
    log_error "Required command not found in PATH: ${cmd}"
    return "${EXIT_ERROR}"
  fi
}

require_root() {
  if [[ "${EUID:-$(id -u)}" -ne 0 ]]; then
    log_error "This action requires root privileges (run via sudo)."
    return "${EXIT_ERROR}"
  fi
}

# Safe KEY=VALUE loader: refuses arbitrary shell execution (no `source`!)
load_kv_config() {
  local cfg_file="$1"
  if [[ ! -f "${cfg_file}" ]]; then
    log_error "Config file not found: ${cfg_file}"
    return "${EXIT_ERROR}"
  fi
  local line key val
  while IFS= read -r line || [[ -n "${line}" ]]; do
    # Strip trailing CR (safe if edited on Windows) and skip comments/blanks
    line="${line%$'\r'}"
    [[ "${line}" =~ ^[[:space:]]*(#|$) ]] && continue
    if [[ ! "${line}" =~ ^[[:space:]]*([A-Z][A-Z0-9_]*)=(.*)$ ]]; then
      log_warn "Ignoring malformed config line in ${cfg_file}: ${line}"
      continue
    fi
    key="${BASH_REMATCH[1]}"
    val="${BASH_REMATCH[2]}"
    # Trim optional surrounding single or double quotes
    if [[ "${val}" =~ ^\"(.*)\"$ ]]; then
      val="${BASH_REMATCH[1]}"
    elif [[ "${val}" =~ ^\'(.*)\'$ ]]; then
      val="${BASH_REMATCH[1]}"
    fi
    printf -v "${key}" '%s' "${val}"
  done < "${cfg_file}"
}

# Track worst status code: OK(0) < WARN(1) < CRIT(2)
worst_status() {
  local current="${1}"
  local candidate="${2}"
  if (( candidate > current )); then
    printf '%s' "${candidate}"
  else
    printf '%s' "${current}"
  fi
}

# Strict integer check (prevents arithmetic injection)
is_uint() {
  [[ "${1:-}" =~ ^[0-9]+$ ]]
}

# Valid Linux POSIX username check (lowercase start, max 32 chars)
is_valid_username() {
  [[ "${1:-}" =~ ^[a-z_][a-z0-9_-]{0,31}$ ]]
}
