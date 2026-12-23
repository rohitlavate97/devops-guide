# NexusOps Linux Server Administration & Automation Toolkit (Phase 01 Project)

Production-grade host administration, health monitoring, SSH hardening audit, account onboarding, service watchdog, and redacted incident diagnostic toolkit for **Ubuntu 26.04 LTS / 24.04 LTS** (cross-compatible with Debian 13 and RHEL 10).

## Quick Verification (Works Locally with GNU Bash 5.2+ / 5.3+)

```bash
bash -n lib/*.sh bin/*.sh tests/*.sh
bash tests/test_toolkit.sh
```

## Components

| Script | Purpose | Key Flags |
| :--- | :--- | :--- |
| `bin/syshealth.sh` | CPU load/core, `MemAvailable%`, swap, `/` disk, failed units, NTP sync | `--json`, `--quiet`, `--config` |
| `bin/disk_guard.sh` | Byte & inode exhaustion across real filesystems, `journald` size, deleted+open files | `--json`, `--check-deleted`, `--config` |
| `bin/ssh_hardening_check.sh` | Audits effective OpenSSH settings (`sshd -T` or offline fixture) + `ssh.socket` mismatch | `--config`, `--json` |
| `bin/log_audit.sh` | Counts SSH failures, invalid users, `sudo` denials, OOM kills, service crashes | `--since`, `--log-file`, `--json` |
| `bin/user_onboard.sh` | Idempotent human (Ed25519 key, locked pw) or `--system` (`nologin`) provisioning | `--user`, `--group`, `--ssh-key-file`, `--system`, `--dry-run` |
| `bin/svc_watchdog.sh` | Bounded-retry restart watchdog for critical `systemd` units | `--services`, `--config`, `--dry-run`, `--json` |
| `bin/bundle_diag.sh` | Creates mode-`0600` redacted diagnostic `.tar.gz` bundle | `--out-dir` |

See Chapter **Phase 01 — Project 01** in the consolidated master book for full architecture diagrams, 24-section walkthrough, failure simulations, and deployment runbooks.
