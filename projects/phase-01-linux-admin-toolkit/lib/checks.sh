#!/usr/bin/env bash
# Pure, unit-testable check helpers for NexusOps Linux Admin Toolkit
if [[ -n "${NEXUS_CHECKS_LOADED:-}" ]]; then
  return 0
fi
readonly NEXUS_CHECKS_LOADED=1

# Evaluate numeric integer usage value against warn and crit thresholds.
# Outputs: OK | WARN | CRIT
eval_threshold() {
  local value="$1"
  local warn="$2"
  local crit="$3"
  if ! [[ "${value}" =~ ^[0-9]+$ && "${warn}" =~ ^[0-9]+$ && "${crit}" =~ ^[0-9]+$ ]]; then
    printf 'ERROR'
    return 3
  fi
  if (( value >= crit )); then
    printf 'CRIT'
    return 2
  elif (( value >= warn )); then
    printf 'WARN'
    return 1
  else
    printf 'OK'
    return 0
  fi
}

# Parse an sshd configuration file (or `sshd -T` output) using first-match-wins
# semantics matching OpenSSH. Outputs normalized lowercase "key value".
parse_sshd_effective() {
  local file="$1"
  local -A seen=()
  local line key val
  while IFS= read -r line || [[ -n "${line}" ]]; do
    line="${line%$'\r'}"
    # Skip comments and empty lines; stop at Match blocks (conditional)
    [[ "${line}" =~ ^[[:space:]]*(#|$) ]] && continue
    [[ "${line}" =~ ^[[:space:]]*[Mm]atch[[:space:]]+ ]] && break
    if [[ "${line}" =~ ^[[:space:]]*([A-Za-z0-9]+)[[:space:]]+(.+)[[:space:]]*$ ]]; then
      key="${BASH_REMATCH[1],,}"
      val="${BASH_REMATCH[2]}"
      # Trim trailing whitespace
      val="${val%"${val##*[![:space:]]}"}"
      if [[ -z "${seen[${key}]+x}" ]]; then
        seen["${key}"]="${val}"
        printf '%s %s\n' "${key}" "${val}"
      fi
    fi
  done < "${file}"
}

# Read host OS Pretty Name safely from /etc/os-release (or override file).
detect_os_name() {
  local os_file="${1:-/etc/os-release}"
  if [[ -r "${os_file}" ]]; then
    local line
    while IFS= read -r line || [[ -n "${line}" ]]; do
      line="${line%$'\r'}"
      if [[ "${line}" =~ ^PRETTY_NAME=\"?([^\"]+)\"?$ ]]; then
        printf '%s' "${BASH_REMATCH[1]}"
        return 0
      fi
    done < "${os_file}"
  fi
  uname -sr
}

# Integer ratio percentage: floor((numerator * 100) / denominator)
calc_pct() {
  local numerator="$1"
  local denominator="$2"
  if [[ ! "${numerator}" =~ ^[0-9]+$ || ! "${denominator}" =~ ^[0-9]+$ || "${denominator}" -eq 0 ]]; then
    printf '0'
    return 1
  fi
  printf '%d' "$(( (numerator * 100) / denominator ))"
}
