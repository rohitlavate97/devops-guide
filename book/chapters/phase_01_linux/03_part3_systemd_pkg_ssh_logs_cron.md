# Phase 01 (Part 3) — `systemd`, Packages, OpenSSH, Logs, Cron/Timers, and Environment Variables

## 1.11 `systemd` and Service Management (Topic 13)

### A. Fundamentals

On modern server distributions (Ubuntu 24.04/26.04, Debian 13, RHEL 9/10), **`systemd`** runs as **PID 1**—the first user-space process launched by the kernel and the parent/reaper of orphaned processes. Compared to legacy SysVinit shell scripts (sequential, PID-file fragile, weak isolation), `systemd` provides:
- **Parallelized dependency-based boot** using targets (replacing runlevels 0–6).
- **Socket and timer activation** (start daemons lazily on traffic or calendar schedules).
- **Automatic cgroup v2 isolation & resource limits** (`MemoryMax=`, `CPUQuota=`, `TasksMax=`).
- **Built-in security sandboxing** (`ProtectSystem=strict`, `NoNewPrivileges=true`, `CapabilityBoundingSet=`).
- **Structured binary logging** (`systemd-journald`).
- **Soft-reboot support** (recent `systemd` & RHEL 10.1+): restarts user space without re-running firmware/kernel boot cycles for faster patching.

### B. Boot & Unit Lifecycle Architecture

```mermaid
flowchart LR
    UEFI["UEFI / Firmware"] --> BOOT["Bootloader (GRUB2 / systemd-boot)"]
    BOOT --> KERN["Linux Kernel + initramfs"]
    KERN --> PID1["systemd (PID 1)"]
    PID1 --> SYSINIT["sysinit.target (mounts, udev, journald, cryptsetup)"]
    SYSINIT --> BASIC["basic.target (sockets, timers, paths)"]
    BASIC --> NET["network-online.target & ssh.socket / sshd"]
    NET --> MULTI["multi-user.target (Servers: Spring Boot, Nginx, DB)"]
    MULTI -. "Desktops only" .-> GUI["graphical.target"]
```

**Core Unit Types:** `.service` (daemons/oneshot jobs), `.socket` (socket activation), `.timer` (scheduled triggers), `.target` (sync groups), `.mount` (filesystems), `.slice` (cgroup resource trees).

**Unit Precedence (Highest Wins):**
1. `/etc/systemd/system/<unit>.d/*.conf` — **Admin drop-in overrides** (always use `systemctl edit` — survives package upgrades!)
2. `/etc/systemd/system/<unit>` — Custom local units
3. `/run/systemd/system/` — Runtime ephemeral units
4. `/usr/lib/systemd/system/` — Vendor/package units (**never edit directly**; overwritten on upgrade!)

**Service `Type=` Quick Reference:**
- `simple` (default): main process stays in foreground; considered started immediately after `fork`.
- `exec`: like `simple`, but waits until `execve()` succeeds before reporting active (catches missing binaries!).
- `notify`: service sends `READY=1` via `sd_notify` once initialized (zero-race readiness for Nginx, PostgreSQL, modern Spring Boot/FastAPI wrappers).
- `forking`: legacy daemon that forks and exits parent (requires `PIDFile=`).
- `oneshot`: short-lived script that exits cleanly (ideal target for `.timer` units).

### C. Production Commands & Hardened Spring Boot / App Unit

```bash
# Inspect boot timing and slowest units
systemd-analyze
systemd-analyze blame | head -n 15
systemd-analyze critical-chain

# Day-to-day lifecycle commands
sudo systemctl daemon-reload                # Required after editing any unit or drop-in
sudo systemctl enable --now nexus-app       # Enable on boot AND start immediately
sudo systemctl status nexus-app --no-pager
sudo systemctl edit nexus-app               # Creates /etc/systemd/system/nexus-app.service.d/override.conf

# Audit unit security exposure score (0.0 safest -> 10.0 wide open!)
systemd-analyze security ssh.service | tail -n 10
systemd-analyze verify /etc/systemd/system/nexus-app.service
```

*Filename:* `/etc/systemd/system/nexus-app.service` *(also included in project toolkit)*

```ini
[Unit]
Description=NexusFlow Sample Application Service
Documentation=https://nexusflow.example/docs
After=network-online.target
Wants=network-online.target

[Service]
Type=exec
User=nexusapp
Group=nexusapp
WorkingDirectory=/opt/nexus/app
EnvironmentFile=-/etc/nexus/app.env
ExecStart=/usr/bin/java -Xms256m -Xmx512m -XX:+ExitOnOutOfMemoryError -jar /opt/nexus/app/app.jar
SuccessExitStatus=143
Restart=on-failure
RestartSec=5s
TimeoutStopSec=30s

# Resource limits (cgroup v2)
MemoryHigh=768M
MemoryMax=1G
CPUQuota=150%
LimitNOFILE=65536
TasksMax=512

# Hardening & sandboxing
NoNewPrivileges=true
PrivateTmp=true
ProtectSystem=strict
ProtectHome=true
ReadWritePaths=/var/lib/nexus /var/log/nexus
ProtectKernelTunables=true
ProtectKernelModules=true
ProtectControlGroups=true
RestrictSUIDSGID=true
LockPersonality=true
CapabilityBoundingSet=
AmbientCapabilities=

[Install]
WantedBy=multi-user.target
```

> **Why `SuccessExitStatus=143`?** When `systemctl stop` sends `SIGTERM` (`15`), the JVM exits gracefully with status `143` (`128 + 15`). Marking `143` as clean avoids false `failed` states and pager alerts during normal deployments!

---

## 1.12 Package Management and Supply-Chain Hygiene (Topic 14)

### A. Cross-Distro Package Manager Matrix

| Task | Ubuntu / Debian (`apt` / `dpkg`) | RHEL / AL2023 (`dnf` / `rpm`) | Alpine (`apk`) |
| :--- | :--- | :--- | :--- |
| Refresh index | `sudo apt update` | `sudo dnf makecache` | `apk update` |
| Install pkg | `sudo apt install -y jq` | `sudo dnf install -y jq` | `apk add --no-cache jq` |
| Search pkg | `apt search chrony` | `dnf search chrony` | `apk search chrony` |
| Security updates | `sudo apt upgrade` (+ `unattended-upgrades`) | `sudo dnf upgrade --security` | `apk upgrade` |
| Query owning pkg | `dpkg -S /usr/sbin/sshd` | `rpm -qf /usr/sbin/sshd` | `apk info -W /usr/sbin/sshd` |
| List pkg files | `dpkg -L openssh-server` | `rpm -ql openssh-server` | `apk info -L openssh` |
| Hold / version lock | `sudo apt-mark hold nginx` | `sudo dnf versionlock add nginx` | Pin `pkg=1.2.3-r0` |
| Verify checksums | `debsums -s` | `rpm -Va` | `apk audit` |

> **Security Rule:** Never pipe remote scripts directly into `sudo bash` (`curl -sSL https://... | sudo bash`). Download to a temp file, verify SHA-256 checksum / GPG signature, inspect it, and prefer signed vendor repositories (keyrings placed in `/etc/apt/keyrings/` with `signed-by=` in `.sources` DEB822 files—legacy `apt-key` is removed/deprecated!). Note also: use `apt-get` in automation scripts for stable CLI output rather than `apt`.

---

## 1.13 SSH and Remote Administration (Topic 15)

### A. Cryptographic Handshake & Architecture

SSH (Secure Shell, TCP port 22 by default) provides encrypted remote shell access, file transfer (`sftp`, `scp` over SFTP protocol), port forwarding, and agentless automation (Ansible in Phase 05).

```mermaid
sequenceDiagram
    participant C as "SSH Client (ssh)"
    participant S as "ssh.socket / sshd Listener"
    participant A as "sshd-auth (Pre-Auth Sandbox, OpenSSH 10+)"
    participant P as "sshd-session (Post-Auth Session)"

    C->>S: TCP connect (port 22)
    S->>P: Spawn per-connection handler
    P-->>C: Version banner (SSH-2.0-OpenSSH_10.2p1)
    C->>P: Key Exchange (mlkem768x25519-sha256 default on 10.0+)
    P-->>C: Host public key signature + shared session secret
    C->>C: Verify server host key in ~/.ssh/known_hosts (MITM defense!)
    P->>A: Delegate untrusted pre-auth parsing (isolated address space)
    C->>A: Client Ed25519 public key signature proof
    A-->>P: Auth succeeded -> unload sshd-auth memory!
    P-->>C: Encrypted interactive PTY or command channel
```

> **Legacy vs. Modern Shift — Three Major OpenSSH Changes You Must Know in 2026:**  
> 1. **Ubuntu 24.04 & 26.04 `ssh.socket` Activation:** SSH listens via **`ssh.socket`**, not a persistent `sshd.service`! Editing `Port 2222` in `/etc/ssh/sshd_config` alone **does nothing**—you must also create a systemd drop-in (`sudo systemctl edit ssh.socket`) clearing `ListenStream=` and setting `ListenStream=2222`, then run `sudo systemctl daemon-reload && sudo systemctl restart ssh.socket`.  
> 2. **OpenSSH 10.0/10.2 (`Debian 13`, `Ubuntu 26.04`):** Completely **removed DSA (`ssh-dss`)**, enabled hybrid **post-quantum key exchange (`mlkem768x25519-sha256`)** by default, and split pre-authentication logic into the isolated **`sshd-auth`** binary (alongside `sshd-session` introduced in 9.8) to shrink pre-auth RCE blast radius.  
> 3. **Use `Ed25519` keys**, never RSA-1024/2048 or DSA. In large enterprises, graduate from static `~/.ssh/authorized_keys` to **SSH User Certificates (CA-signed short-lived certs)** or **AWS Systems Manager Session Manager** (zero inbound port 22!).

### C. Key Generation, Bastion `ProxyJump`, and Hardened `sshd_config.d`

```bash
# Generate a passphrase-protected Ed25519 key (client workstation)
ssh-keygen -t ed25519 -a 100 -C "alice@nexusflow.example" -f ~/.ssh/id_ed25519_nexus

# Copy public key to server (only while password bootstrap is still open)
ssh-copy-id -i ~/.ssh/id_ed25519_nexus.pub alice@203.0.113.10
```

*Client config:* `~/.ssh/config` *(use `chmod 0600 ~/.ssh/config`)*

```sshconfig
Host nexus-bastion
    HostName 203.0.113.10
    User alice
    IdentityFile ~/.ssh/id_ed25519_nexus
    IdentitiesOnly yes
    ServerAliveInterval 60
    ServerAliveCountMax 3

Host nexus-app-01
    HostName 10.20.1.15
    User alice
    ProxyJump nexus-bastion
    IdentityFile ~/.ssh/id_ed25519_nexus
    IdentitiesOnly yes
    ForwardAgent no
```

> **Security Warning — Never Enable `ForwardAgent yes` to Untrusted/Shared Hosts:** A compromised root user on the jump host can hijack your forwarded SSH agent socket to authenticate as you to every internal server or Git repo. **`ProxyJump` (`-J`)** keeps private-key signing strictly on your local laptop!

*Server drop-in:* `/etc/ssh/sshd_config.d/99-nexus-hardening.conf` *(Note: OpenSSH reads the **first match wins** across `.d` files—`00-` wins over `99-` if a cloud-init `50-cloud-init.conf` sets `PasswordAuthentication yes`! Always verify effective config with `sudo sshd -T`.)*

```text
# Verified against OpenSSH 9.6p1 (Ubuntu 24.04) and 10.2p1 (Ubuntu 26.04)
# Validate BEFORE reloading: sudo sshd -t && sudo sshd -T | grep -E 'permitroot|passwordauth|kbdint|allowgroups'
# Note: Use prefix 01- if /etc/ssh/sshd_config.d/50-cloud-init.conf overrides settings!

PermitRootLogin no
PasswordAuthentication no
KbdInteractiveAuthentication no
PermitEmptyPasswords no
PubkeyAuthentication yes
AuthenticationMethods publickey
AllowGroups nexusops
MaxAuthTries 3
MaxSessions 4
LoginGraceTime 30
ClientAliveInterval 300
ClientAliveCountMax 2
X11Forwarding no
AllowAgentForwarding no
AllowTcpForwarding local
PermitUserEnvironment no
LogLevel VERBOSE
```

> **Lockout Prevention Protocol:** Never reload SSH and immediately log out. Open **Terminal 2**, run `sudo sshd -t`, reload (`sudo systemctl reload ssh` or `restart ssh.socket`), and **successfully log in from Terminal 2** while keeping Terminal 1 open as your rollback session!

---

## 1.14 Log Management, `journalctl`, `rsyslog`, and Time Sync (Topic 16)

### A. Logging Architecture

```mermaid
flowchart LR
    APPS["App stdout/stderr & syslog()"] --> JD["systemd-journald (Binary Journal, Structured Fields)"]
    KERN["Kernel Ring Buffer (kmsg)"] --> JD
    JD --> DISK["/var/log/journal/ (Persistent, Rate-Limited)"]
    JD -. "Optional forward" .-> RS["rsyslog -> /var/log/{auth,syslog}.log"]
    RS --> LR["logrotate (compress, size/daily, copytruncate/reload)"]
    DISK -. "Phase 14 Shipping" .-> OBS["Loki / Elasticsearch / Vector / Promtail"]
```

> **Legacy vs. Modern Shift — Ubuntu 26.04 Switches Default NTP to `chrony`:**  
> Accurate UTC timestamps across nodes are mandatory for correlating logs, validating TLS/JWTs, and running `etcd`/Kafka. While Ubuntu 24.04 defaults to `systemd-timesyncd`, **Ubuntu 26.04 LTS defaults to `chrony` 4.8** with authenticated **NTS (Network Time Security)** enabled via `/etc/chrony/sources.d/ubuntu-ntp-pools.sources`.

### C. High-Signal `journalctl` & Time Verification Commands

```bash
# Ensure persistent journald storage survives reboots
# /etc/systemd/journald.conf.d/10-nexus.conf:
#   [Journal]
#   Storage=persistent
#   SystemMaxUse=2G
#   MaxRetentionSec=30day

# Filter by unit, boot, time window, priority (0=emerg .. 7=debug)
sudo journalctl -u nexus-app.service --since "2 hours ago" -p warning --no-pager
sudo journalctl -b -1 -p err --no-pager          # Errors from the PREVIOUS crashed boot!
sudo journalctl -u ssh -u ssh.socket -f           # Live tail SSH auth events
sudo journalctl --disk-usage
sudo journalctl --vacuum-time=14d

# Verify UTC clock synchronization (Ubuntu 26.04 chrony vs 24.04 timesyncd)
timedatectl status
chronyc tracking 2>/dev/null || timedatectl timesync-status
```

---

## 1.15 Cron Jobs vs. `systemd` Timers (Topic 17)

### A. Understanding Cron's Hidden Pitfalls

`cron` parses 5 time fields plus command: `minute hour day-of-month month day-of-week command`. **Three classic production outages caused by naive cron entries:**
1. **Minimal `PATH`:** Cron runs with `/usr/bin:/bin`, breaking scripts expecting `/usr/local/bin` or venvs.
2. **Silent overlapping runs:** If a job scheduled every 5 minutes takes 7 minutes, duplicate processes pile up until RAM/CPU collapses—always wrap with **`flock -n`**.
3. **Missed runs during downtime:** If a host reboots at 02:00, a `02:00` cron job is skipped silently (`anacron` or `systemd` `Persistent=true` fixes this!).

```cron
# /etc/cron.d/nexus-toolkit (requires username column; mode 0644, root:root)
SHELL=/bin/bash
PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin
MAILTO=""

# Run health probe every 5 minutes, prevent overlap with flock, log via logger to journald
*/5 * * * * nexusops /usr/bin/flock -n /run/lock/nexus-health.lock /opt/nexus-toolkit/bin/syshealth.sh --json | /usr/bin/logger -t nexus-health
```

### E. Trade-Off: `cron` vs. `systemd` Timers

| Dimension | `cron` (`/etc/cron.d`) | `systemd` `.timer` + `.service` |
| :--- | :--- | :--- |
| **Missed-run catchup** | No (needs `anacron`) | Built-in `Persistent=true` |
| **Sub-minute scheduling** | No (min 1 minute) | Yes (seconds/milliseconds) |
| **Jitter / thundering herd** | Manual `sleep $((RANDOM % 60))` | Built-in `RandomizedDelaySec=120` |
| **Resource limits & sandboxing** | Manual `ulimit` / `flock` | Full `MemoryMax=`, `CPUQuota=`, `ProtectSystem=`, auto no-overlap |
| **Observability** | Scatters mail/syslog | Unified `systemctl list-timers --all` + `journalctl -u` |
| **Portability (Alpine/minimal containers)** | Available everywhere | Requires `systemd` PID 1 |

**Engineering Verdict:** Prefer **`systemd` timers** on modern Linux VMs/servers (Ubuntu/Debian/RHEL). Keep `cron` only for legacy compatibility or lightweight non-`systemd` containers (and even in Kubernetes, graduate to **`CronJob`** in Phase 12).

---

## 1.16 Environment Variables and Shell Startup Order (Topic 18)

### A. Fundamentals

An **environment variable** is a key–value pair passed from a parent process to its children via the `execve()` environment array (viewable in `/proc/<pid>/environ`). A plain **shell variable** (`FOO=bar`) stays *local to the current shell*; **`export FOO=bar`** promotes it into the environment inherited by child processes.

**Shell Initialization Order (Why "`JAVA_HOME` works interactively but fails in cron/systemd!"):**

| Invocation Type | Files Sourced (Bash) | Typical Example |
| :--- | :--- | :--- |
| **Interactive Login** | `/etc/profile` → `/etc/profile.d/*.sh` → first of `~/.bash_profile`, `~/.bash_login`, `~/.profile` | SSH login session |
| **Interactive Non-Login** | `/etc/bash.bashrc` → `~/.bashrc` | Opening a new GUI terminal tab |
| **Non-Interactive Non-Login** | None automatically (inherits parent env + optional `$BASH_ENV`) | **`cron`, `systemd`, CI/CD scripts, Ansible!** |

```bash
# Inspect environment safely (avoid printing secrets in shared logs/CI!)
printenv PATH HOME LANG
env | sort | grep -vE 'SECRET|TOKEN|PASSWORD|KEY'   # Safer listing

# System-wide static env (NOT a shell script — KEY=value only, no export!)
# /etc/environment

# Proper secret delivery for services: root-owned 0600 file read by systemd EnvironmentFile=
# Note: /proc/<pid>/environ is readable by same UID and root — never put secrets on CLI args (ps aux exposes argv!)
```

> **Security Rule:** **Never pass secrets as command-line flags** (`--db-password=xyz`), because **every local user** can read `/proc/<pid>/cmdline` via `ps aux`! Use `EnvironmentFile=` (`0600`), mounted secret files, or a secrets manager (AWS Secrets Manager / HashiCorp Vault in Phases 11 & 15).
