#!/usr/bin/env bash
# user_onboard.sh — Idempotent hardened user or service-account onboarding
# Defaults to safe execution only with explicit flags; supports --dry-run.
set -Eeuo pipefail
IFS=$'\n\t'

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=../lib/common.sh
source "${SCRIPT_DIR}/../lib/common.sh"

usage() {
  cat <<'EOF'
Usage:
  Human user   : user_onboard.sh --user <name> --group <grp> --ssh-key-file <pub> [--dry-run]
  System user  : user_onboard.sh --user <name> --group <grp> --system [--home <dir>] [--dry-run]

Safety guarantees:
  - Validates POSIX usernames and rejects 'root'
  - Locks password (SSH key only for human users; /usr/sbin/nologin for system accounts)
  - Sets strict permissions: ~/.ssh (0700), authorized_keys (0600)
  - Verifies SSH key begins with a strong algorithm (ssh-ed25519 / ecdsa-sha2- / sk-ssh-ed25519)
  - Refuses DSA (ssh-dss) keys (removed in OpenSSH 10.0+)
EOF
}

run_cmd() {
  local dry_run="$1"; shift
  if (( dry_run == 1 )); then
    log_info "[DRY-RUN] $*"
  else
    "$@"
  fi
}

validate_pubkey() {
  local keyfile="$1"
  if [[ ! -r "${keyfile}" ]]; then
    log_error "SSH public key file not readable: ${keyfile}"
    return "${EXIT_ERROR}"
  fi
  local line
  line="$(grep -vE '^[[:space:]]*(#|$)' "${keyfile}" | head -n 1 || true)"
  if [[ -z "${line}" ]]; then
    log_error "SSH public key file is empty: ${keyfile}"
    return "${EXIT_ERROR}"
  fi
  if [[ "${line}" =~ ^ssh-dss ]]; then
    log_error "Refusing insecure DSA (ssh-dss) key — removed in OpenSSH 10.0+"
    return "${EXIT_ERROR}"
  fi
  if [[ ! "${line}" =~ ^(ssh-ed25519|sk-ssh-ed25519@openssh\.com|ecdsa-sha2-nistp(256|384|521)|ssh-rsa)[[:space:]]+[A-Za-z0-9+/=]+ ]]; then
    log_error "Unrecognized or malformed SSH public key format in ${keyfile}"
    return "${EXIT_ERROR}"
  fi
  printf '%s\n' "${line}"
}

main() {
  local username="" groupname="" keyfile="" home_dir="" is_system=0 dry_run=0
  while (( $# > 0 )); do
    case "$1" in
      --user)         [[ $# -ge 2 ]] || return "${EXIT_ERROR}"; username="$2"; shift 2 ;;
      --group)        [[ $# -ge 2 ]] || return "${EXIT_ERROR}"; groupname="$2"; shift 2 ;;
      --ssh-key-file) [[ $# -ge 2 ]] || return "${EXIT_ERROR}"; keyfile="$2"; shift 2 ;;
      --home)         [[ $# -ge 2 ]] || return "${EXIT_ERROR}"; home_dir="$2"; shift 2 ;;
      --system)       is_system=1; shift ;;
      --dry-run)      dry_run=1; shift ;;
      -h|--help)      usage; return "${EXIT_OK}" ;;
      *) log_error "Unknown option: $1"; usage >&2; return "${EXIT_ERROR}" ;;
    esac
  done

  if [[ -z "${username}" || -z "${groupname}" ]]; then
    log_error "Both --user and --group are required."
    return "${EXIT_ERROR}"
  fi
  if ! is_valid_username "${username}" || ! is_valid_username "${groupname}"; then
    log_error "Invalid username or group name (POSIX lowercase [a-z_][a-z0-9_-]{0,31})."
    return "${EXIT_ERROR}"
  fi
  if [[ "${username}" == "root" ]]; then
    log_error "Refusing to manage 'root' account."
    return "${EXIT_ERROR}"
  fi

  local pubkey=""
  if (( is_system == 0 )); then
    if [[ -z "${keyfile}" ]]; then
      log_error "Human user requires --ssh-key-file <pubkey>."
      return "${EXIT_ERROR}"
    fi
    pubkey="$(validate_pubkey "${keyfile}")"
    home_dir="${home_dir:-/home/${username}}"
  else
    home_dir="${home_dir:-/opt/${username}}"
  fi

  if (( dry_run == 0 )); then
    require_root
  fi

  # Ensure group exists (idempotent)
  if ! getent group "${groupname}" >/dev/null 2>&1; then
    if (( is_system == 1 )); then
      run_cmd "${dry_run}" groupadd --system "${groupname}"
    else
      run_cmd "${dry_run}" groupadd "${groupname}"
    fi
  else
    log_info "Group '${groupname}' already exists."
  fi

  # Create user if missing (idempotent)
  if ! id "${username}" >/dev/null 2>&1; then
    if (( is_system == 1 )); then
      run_cmd "${dry_run}" useradd --system --gid "${groupname}" --home-dir "${home_dir}" \
        --no-create-home --shell /usr/sbin/nologin --comment "NexusFlow Service Account" "${username}"
    else
      run_cmd "${dry_run}" useradd --create-home --home-dir "${home_dir}" \
        --shell /bin/bash --groups "${groupname}" --comment "NexusFlow Ops User" "${username}"
      run_cmd "${dry_run}" passwd -l "${username}"
    fi
    log_info "Provisioned user '${username}' (system=${is_system})."
  else
    log_info "User '${username}' already exists — verifying group membership & SSH key."
    if (( is_system == 0 )); then
      run_cmd "${dry_run}" usermod -aG "${groupname}" "${username}"
    fi
  fi

  # Install authorized_keys idempotently for human accounts
  if (( is_system == 0 )); then
    local ssh_dir="${home_dir}/.ssh"
    local auth_keys="${ssh_dir}/authorized_keys"
    if (( dry_run == 1 )); then
      log_info "[DRY-RUN] install -d -m 0700 -o ${username} -g ${username} ${ssh_dir}"
      log_info "[DRY-RUN] append validated key to ${auth_keys} (mode 0600)"
    else
      install -d -m 0700 -o "${username}" -g "${username}" "${ssh_dir}"
      touch "${auth_keys}"
      if ! grep -Fxq "${pubkey}" "${auth_keys}"; then
        printf '%s\n' "${pubkey}" >> "${auth_keys}"
        log_info "Added SSH public key to ${auth_keys}."
      else
        log_info "SSH public key already present in ${auth_keys}."
      fi
      chown "${username}:${username}" "${auth_keys}"
      chmod 0600 "${auth_keys}"
    fi
  fi

  log_info "Onboarding complete for '${username}'."
  return "${EXIT_OK}"
}

main "$@"
