#!/usr/bin/env bash
# Offline unit & contract tests for NexusOps Linux Admin Toolkit
# Runs cleanly on Linux AND Git Bash 5.2+/5.3+ without root privileges.
set -Eeuo pipefail
IFS=$'\n\t'

ROOT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
# shellcheck source=../lib/common.sh
source "${ROOT_DIR}/lib/common.sh"
# shellcheck source=../lib/checks.sh
source "${ROOT_DIR}/lib/checks.sh"

PASS=0
FAIL=0

assert_eq() {
  local label="$1" expected="$2" actual="$3"
  if [[ "${expected}" == "${actual}" ]]; then
    printf '  [PASS] %s\n' "${label}"
    PASS=$(( PASS + 1 ))
  else
    printf '  [FAIL] %s (expected=%q, actual=%q)\n' "${label}" "${expected}" "${actual}" >&2
    FAIL=$(( FAIL + 1 ))
  fi
}

assert_rc() {
  local label="$1" expected_rc="$2"
  shift 2
  local actual_rc=0
  "$@" >/dev/null 2>&1 || actual_rc=$?
  assert_eq "${label}" "${expected_rc}" "${actual_rc}"
}

printf '=== Running NexusOps Phase 01 Toolkit Test Suite ===\n'

# 1. Threshold evaluation
out="$(eval_threshold 50 80 90)"; assert_eq "eval_threshold OK" "OK" "${out}"
rc=0; out="$(eval_threshold 80 80 90)" || rc=$?; assert_eq "eval_threshold WARN val" "WARN" "${out}"; assert_eq "eval_threshold WARN rc" "1" "${rc}"
rc=0; out="$(eval_threshold 95 80 90)" || rc=$?; assert_eq "eval_threshold CRIT val" "CRIT" "${out}"; assert_eq "eval_threshold CRIT rc" "2" "${rc}"
rc=0; out="$(eval_threshold abc 80 90)" || rc=$?; assert_eq "eval_threshold invalid rc" "3" "${rc}"

# 2. JSON escaping & username validation & calc_pct
assert_eq "json_escape quotes+backslash" 'a\"b\\c' "$(json_escape 'a"b\c')"
assert_rc "valid username alice" 0 is_valid_username "alice"
assert_rc "invalid username Upper" 1 is_valid_username "Alice"
assert_rc "invalid username injection" 1 is_valid_username "bob;rm -rf /"
assert_eq "calc_pct 3/4" "75" "$(calc_pct 3 4)"
assert_rc "calc_pct divide by zero" 1 calc_pct 5 0

# 3. Safe KV config loader ignores comments & trims quotes
TMP_CFG="$(mktemp)"
trap 'rm -f -- "${TMP_CFG}"' EXIT
cat > "${TMP_CFG}" <<'EOF'
# comment line
MEM_WARN_PCT=77
WATCH_SERVICES="ssh.socket,chronyd"
EOF
load_kv_config "${TMP_CFG}"
assert_eq "load_kv_config int" "77" "${MEM_WARN_PCT}"
assert_eq "load_kv_config quoted string" "ssh.socket,chronyd" "${WATCH_SERVICES}"

# 4. SSH hardening check — hardened fixture (first-match-wins!)
assert_rc "ssh_hardening hardened fixture PASS" 0 \
  bash "${ROOT_DIR}/bin/ssh_hardening_check.sh" --config "${ROOT_DIR}/tests/fixtures/sample_sshd_hardened.conf" --json

# 5. SSH hardening check — weak fixture must FAIL (exit 2)
assert_rc "ssh_hardening weak fixture FAIL" 2 \
  bash "${ROOT_DIR}/bin/ssh_hardening_check.sh" --config "${ROOT_DIR}/tests/fixtures/sample_sshd_weak.conf" --json

# 6. Log audit against fixture containing SSH fail, invalid user, sudo denial, OOM, systemd fail
AUDIT_JSON="$(bash "${ROOT_DIR}/bin/log_audit.sh" --log-file "${ROOT_DIR}/tests/fixtures/sample_auth.log" --json || true)"
printf '%s\n' "${AUDIT_JSON}" | grep -q '"ssh_failed":1' && assert_eq "log_audit ssh_failed=1" "ok" "ok" || assert_eq "log_audit ssh_failed=1" "match" "${AUDIT_JSON}"
printf '%s\n' "${AUDIT_JSON}" | grep -q '"oom_events":1' && assert_eq "log_audit oom_events=1" "ok" "ok" || assert_eq "log_audit oom_events=1" "match" "${AUDIT_JSON}"
printf '%s\n' "${AUDIT_JSON}" | grep -q '"service_failed":1' && assert_eq "log_audit service_failed=1" "ok" "ok" || assert_eq "log_audit service_failed=1" "match" "${AUDIT_JSON}"
assert_rc "log_audit critical exit code 2" 2 \
  bash "${ROOT_DIR}/bin/log_audit.sh" --log-file "${ROOT_DIR}/tests/fixtures/sample_auth.log" --json

# 7. User onboard safety checks (no root needed for validation/dry-run paths!)
TMP_KEY="$(mktemp)"
printf 'ssh-dss AAAAB3NzaC1kc3MAAACB fake@host\n' > "${TMP_KEY}"
assert_rc "user_onboard rejects DSA key" 3 \
  bash "${ROOT_DIR}/bin/user_onboard.sh" --user bob --group nexusops --ssh-key-file "${TMP_KEY}" --dry-run
rm -f -- "${TMP_KEY}"

TMP_EDKEY="$(mktemp)"
printf 'ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIMockTestKeyForUnitTestsOnly test@nexusflow.example\n' > "${TMP_EDKEY}"
assert_rc "user_onboard rejects root" 3 \
  bash "${ROOT_DIR}/bin/user_onboard.sh" --user root --group nexusops --ssh-key-file "${TMP_EDKEY}" --dry-run
assert_rc "user_onboard dry-run Ed25519 succeeds" 0 \
  bash "${ROOT_DIR}/bin/user_onboard.sh" --user bob --group nexusops --ssh-key-file "${TMP_EDKEY}" --dry-run
rm -f -- "${TMP_EDKEY}"

# 8. syshealth.sh smoke check (--help exits 0; --json emits valid-shaped JSON)
assert_rc "syshealth --help" 0 bash "${ROOT_DIR}/bin/syshealth.sh" --help
HEALTH_OUT="$(bash "${ROOT_DIR}/bin/syshealth.sh" --json || true)"
printf '%s\n' "${HEALTH_OUT}" | grep -q '"checks":' && assert_eq "syshealth emits JSON checks" "ok" "ok" || assert_eq "syshealth emits JSON checks" "match" "${HEALTH_OUT}"

printf '=== Summary: PASS=%d FAIL=%d ===\n' "${PASS}" "${FAIL}"
(( FAIL == 0 ))
