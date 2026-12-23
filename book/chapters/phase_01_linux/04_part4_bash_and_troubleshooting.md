# Phase 01 (Part 4) — Bash 5.3 Scripting Foundations and Linux Troubleshooting

## 1.17 Bash Scripting for Production Automation (Topic 19)

### A. Fundamentals

Bash is the **glue language** of Linux administration, container entrypoints, and CI/CD steps. We dive deeper into Bash + Python automation architecture in **Phase 04**; here we establish the **safe, production-grade Bash subset** required to build the Phase 01 toolkit without shooting yourself in the foot.

**Why "quick" Bash scripts fail in production:**
1. Missing `set -euo pipefail`: a failed `cd /missing/dir` causes `rm -rf *` to wipe the **wrong directory**.
2. Unquoted expansions (`rm -rf $DIR`): spaces or glob characters split into multiple arguments (`word splitting` + `pathname expansion`).
3. Using `[ $x = "ok" ]` instead of `[[ "$x" == "ok" ]]`: crashes on empty strings or spaces.
4. Ignoring `trap` cleanup: leaves temp files, lock files, or half-written state on errors/signals.

### C. Production-Grade Bash 5.3 Template

> **Modern Bash 5.3 Note (Ubuntu 26.04 ships 5.3.9; RHEL 10/Ubuntu 24.04 ship 5.2.x):**  
> Bash 5.3 introduces **current-shell command substitution** (`${ cmd; }` and `${| cmd; }`), avoiding a `fork()` subshell for high-frequency loops! However, if your scripts must also run on Ubuntu 24.04 (`5.2.21`) or Debian 13 (`5.2.37`), **stick to portable Bash 5.x syntax (`$(cmd)`)** and declare the minimum compatible version in your README.

```bash
#!/usr/bin/env bash
# Verified portable on GNU Bash 5.2+ and 5.3+ (Ubuntu 24.04 / 26.04, Debian 13, RHEL 10)
set -Eeuo pipefail
IFS=$'\n\t'

readonly SCRIPT_NAME="$(basename "${BASH_SOURCE[0]}")"
TMP_DIR=""

log_info()  { printf '%s [INFO]  %s: %s\n' "$(date -u +'%Y-%m-%dT%H:%M:%SZ')" "${SCRIPT_NAME}" "$*" >&2; }
log_error() { printf '%s [ERROR] %s: %s\n' "$(date -u +'%Y-%m-%dT%H:%M:%SZ')" "${SCRIPT_NAME}" "$*" >&2; }

cleanup() {
  local rc=$?
  if [[ -n "${TMP_DIR}" && -d "${TMP_DIR}" ]]; then
    rm -rf -- "${TMP_DIR}"
  fi
  return "${rc}"
}
trap cleanup EXIT
trap 'log_error "Line ${LINENO}: command failed (exit $?)"' ERR

main() {
  local dry_run=0
  local target=""

  while getopts ":nt:h" opt; do
    case "${opt}" in
      n) dry_run=1 ;;
      t) target="${OPTARG}" ;;
      h) printf 'Usage: %s [-n] -t <target>\n' "${SCRIPT_NAME}"; return 0 ;;
      :) log_error "Option -${OPTARG} requires an argument"; return 2 ;;
      \?) log_error "Unknown option: -${OPTARG}"; return 2 ;;
    esac
  done

  if [[ -z "${target}" ]]; then
    log_error "Missing required -t <target>"
    return 2
  fi

  # Associative array (Bash 4+) and safe double-quoted expansion
  local -A thresholds=( [cpu]=85 [mem]=90 [disk]=85 )
  TMP_DIR="$(mktemp -d)"

  # Always double-quote arrays when iterating: "${arr[@]}"
  local -a services=(sshd chronyd systemd-journald)
  for svc in "${services[@]}"; do
    log_info "target=${target} svc=${svc} disk_limit=${thresholds[disk]}% dry_run=${dry_run}"
  done
}

main "$@"
```

### Mandatory `set -euo pipefail` Gotchas (Read Carefully!)

- **`set -e` does NOT trigger** inside `if cmd; then`, `cmd || true`, or left-hand sides of `&&`/`||`.
- **`grep` returns exit code `1` when zero lines match**, which aborts a `set -e` script! Guard intentional non-matches with `grep ... || true` or check explicitly inside `if`.
- **`head` / `SIGPIPE` with `pipefail`:** `cat bigfile | head -n 5` can return `141` (`SIGPIPE`) when `head` closes the pipe early! Prefer `head -n 5 bigfile` or `awk 'NR<=5'`.
- **Static analysis:** Run **`shellcheck`** on every script before committing (automated inside GitHub Actions in Phase 07!).

### E. When to Stop Using Bash and Switch to Python (or Go)

| Use **Bash** when... | Switch to **Python / Go** when... |
| :--- | :--- |
| Orchestrating existing CLI tools (`systemctl`, `rsync`, `tar`, `df`) | Parsing/building nested JSON, YAML, or calling REST APIs with retries |
| Short (< ~150 lines), linear ops wrappers, container entrypoints | Complex data structures, concurrent I/O, unit-test-heavy logic |
| Target host lacks Python runtime | Maintainability across a team of software/AI engineers matters |

---

## 1.18 Systematic Linux Troubleshooting Methodology (Topic 20)

### A. Never Guess — Use the USE Method & 5-Minute Triage Ladder

Inspired by Brendan Gregg's **USE Method**, inspect every hardware/OS resource (CPU, Memory, Disk I/O, Network, File Descriptors, Inodes) along three axes:
- **U — Utilization:** % of time busy or capacity allocated (e.g., disk 92% used, CPU 98% busy).
- **S — Saturation:** queued work waiting for the resource (e.g., load average > vCPU count, `vmstat` `r` > cores, disk `avgqu-sz`).
- **E — Errors:** kernel/driver/app error counters (OOM kills, dropped NIC packets, I/O errors, TLS failures).

### B. Incident Triage Decision Flowchart

```mermaid
flowchart TD
    START["Alert: Host Down / Slow / App Failing"] --> REACH{"Can you SSH in?"}
    REACH -- "No" --> CONS["Check Cloud Serial Console / Security Group / ssh.socket / Host Memory Exhaustion"]
    REACH -- "Yes" --> TRIAGE["60-Second Triage: uptime, dmesg -T, vmstat 1 3, free -h, df -hT, df -ih, systemctl --failed"]
    TRIAGE --> SIG{"Primary Anomaly?"}
    SIG -- "Disk or Inode 100%" --> DISK["du -xh /var, lsof +L1 (deleted open files), journalctl --vacuum-size"]
    SIG -- "Mem low / exit 137" --> MEM["journalctl -k OOM, ps --sort=-rss, inspect JVM -Xmx / Python mmap / cgroup memory.max"]
    SIG -- "High Load / CPU" --> CPU["Check vmstat r vs b: r high = CPU burn (top/perf/py-spy); b high = I/O wait (iostat -xz)"]
    SIG -- "Service Failed" --> SVC["systemctl status <unit>, journalctl -u <unit> -n 100, strace/ldd/permissions/AppArmor"]
    SIG -- "Port / Network Error" --> NET["ss -tlnp, firewall (ufw/nft), DNS /etc/resolv.conf -> escalate to Phase 02"]
```

### F. Runbook: Top 10 Production Linux Failure Scenarios

| # | Symptom | Likely Root Cause | First Diagnostic Command | Safe Remediation |
| :---: | :--- | :--- | :--- | :--- |
| 1 | `No space left on device` (yet `df -h` shows 40% free!) | **Inode exhaustion** (millions of tiny session/cache files) | `df -ih` + `find /var -xdev -printf '%h\n' \| sort \| uniq -c \| sort -rn \| head` | Purge stale cache dir (`find ... -delete` — faster than `rm *` which hits `ARG_MAX`) |
| 2 | `df -h` 100% after deleting big log | **Deleted-but-open file descriptor** | `sudo lsof +L1` | Truncate `: > /proc/<pid>/fd/<fd>` or `systemctl reload <svc>` |
| 3 | Service killed silently with **exit `137`** | **OOM killer** (host or cgroup v2 `memory.max`) | `sudo journalctl -k -g "Out of memory\|Killed"` | Right-size `-Xmx` / worker count / `MemoryMax=`; fix leak |
| 4 | Load avg `25.0` on 4-core VM, CPU only `10%` | Processes stuck in **`D` state** (hung NFS/disk/I/O) | `vmstat 1 5` (check `b`, `wa`) + `ps -eo stat,pid,wchan,comm \| awk '$1~/D/'` | Check storage/NFS health; soft-unmount/reboot if hardware dead |
| 5 | `Address already in use` | Orphaned process or duplicate unit bound to port | `sudo ss -tlnp 'sport = :8080'` | Stop conflicting unit cleanly; verify `Restart=` loop isn't thrashing |
| 6 | SSH port edited in `sshd_config`, still listening on `22` | **Ubuntu 24.04+/26.04+ `ssh.socket` activation** | `sudo systemctl status ssh.socket` + `sudo ss -tlnp` | Add `ssh.socket` drop-in clearing `ListenStream=`, `daemon-reload`, restart socket |
| 7 | `Permission denied` despite `0644` / `0755` | Missing parent **`x`**, **AppArmor/SELinux**, or read-only mount (`ro`) | `namei -l /path/to/file`, `aa-status` / `getenforce`, `findmnt` | Fix dir execute bit, LSM label (`restorecon`), or remount error cause |
| 8 | VM drops into **Emergency Mode** on boot | Broken **`/etc/fstab`** UUID or detached data volume | Console: `journalctl -xb` + `cat /etc/fstab` | Comment bad line / add `nofail`; test with `sudo findmnt --verify` |
| 9 | TLS cert / JWT / `etcd` auth suddenly failing | **Clock skew** (`chrony` / NTP broken or VM resume drift) | `timedatectl status` + `chronyc sources -v` | Restart `chrony`, verify UDP/123 (and TCP/4460 for NTS) outbound |
| 10 | Script works in SSH, fails in `cron` / `systemd` | Missing `PATH`, env vars, or `/bin/sh` (`dash`) bashisms | Run with `env -i /bin/sh -c '<cmd>'` | Use `#!/usr/bin/env bash`, absolute paths, explicit `PATH` / `EnvironmentFile=` |

### The 60-Second Linux Triage Checklist (Keep Ready for On-Call)

```bash
uptime                                   # 1. Load averages vs vCPU count (nproc)
dmesg -T --level=err,warn | tail -n 20   # 2. Kernel/OOM/disk/hardware errors
vmstat 1 5                               # 3. Run queue (r), D-state (b), swap (si/so), CPU (us/sy/id/wa/st)
free -h                                  # 4. Available memory & swap pressure
df -hT && df -ih                         # 5. Byte space AND inode utilization
iostat -xz 1 3                           # 6. Disk latency (await) & saturation (%util)
ss -s && ss -tlnp                        # 7. Socket summary & listening ports
systemctl --failed --no-pager            # 8. Failed systemd units
journalctl -p err --since "30 min ago" --no-pager | tail -n 30
```
