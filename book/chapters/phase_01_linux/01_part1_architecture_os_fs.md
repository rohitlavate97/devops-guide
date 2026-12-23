# Phase 01 — Linux Administration and Operating System Fundamentals

> **Verified Phase 01 Baseline (December 2026):**  
> **Primary Lab OS:** Ubuntu 26.04 LTS (*Resolute Raccoon* — Kernel 7.0 GA, `systemd` v259, OpenSSH 10.2p1, GNU Bash 5.3.9, Chrony 4.8)  
> **Enterprise Cross-Checks:** Ubuntu 24.04 LTS (*Noble Numbat* — Kernel 6.8, `systemd` v255.4, OpenSSH 9.6p1, Bash 5.2.21), Debian 13.8 (*Trixie* — Kernel 6.12 LTS, `systemd` 257, OpenSSH 10.0p1), RHEL 10.3 (Kernel 6.12.0 series, OpenSSH 9.9, Image Mode `bootc`), Alpine Linux 3.25.1 (`musl`, BusyBox, OpenRC)  
> **Phase Project:** `projects/phase-01-linux-admin-toolkit/` — *NexusOps Linux Server Administration & Automation Toolkit*

---

## 1.1 Introduction to Linux and Distributions (Topics 1–2)

### A. Fundamentals

**What is Linux?**  
Strictly speaking, **Linux** is a monolithic, Unix-like operating system **kernel** first released by Linus Torvalds in 1991. What engineers call "a Linux server" is a **Linux distribution** combining the Linux kernel with a C standard library (`glibc` or `musl`), user-space utilities (GNU Coreutils or BusyBox), an init/service manager (`systemd` or OpenRC), a package manager (`apt`, `dnf`, or `apk`), and security frameworks (AppArmor or SELinux).

**Why is it needed and what problem does it solve?**  
Modern backend, cloud, and AI infrastructure requires an operating system that is:
- **Automatable and headless-first:** text configuration files, deterministic CLI interfaces, and scriptable APIs (`systemd`, `/proc`, `/sys`).
- **Predictably licensed and open-source:** inspectable source code, zero per-core OS license tax at hyperscale, and fast CVE patching across CPU architectures (`x86_64`, `arm64`/Graviton, RISC-V).
- **Container- and GPU-native:** Linux primitives (**namespaces**, **cgroups v2**, **OverlayFS**, **eBPF**) *are* the runtime foundation of Docker, Kubernetes, and modern NVIDIA CUDA/ROCm AI compute nodes.

**When to use vs. when not to use Linux:**
- **Use Linux** for web/API servers (Spring Boot, FastAPI, Node.js, Go), databases, message brokers, Kubernetes nodes, CI/CD runners, and ML/LLM training and inference servers.
- **Avoid raw Linux VM administration** when a managed platform eliminates undifferentiated heavy lifting (for example, AWS RDS instead of self-managed PostgreSQL patches on a small team), or when workloads specifically require Windows kernel APIs (.NET Framework legacy apps, Active Directory Domain Controllers, Windows desktop automation).

### B. Distribution Families Compared

Understanding **lineage** prevents wasted debugging hours—commands, paths, and security modules differ sharply across families:

| Family / Distro | Verified Release | C Library / Init | Package Mgr | Default LSM | Typical Production Role |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Ubuntu LTS** (Debian lineage) | **26.04 LTS** / **24.04 LTS** | `glibc` / `systemd` (259 / 255.4) | `apt` / `dpkg` | AppArmor | Cloud VMs, EKS/GKE worker nodes, GPU/CUDA AI hosts, developer workstations |
| **Debian** (Upstream) | **13.8** (*Trixie*) | `glibc` / `systemd` (257) | `apt` / `dpkg` | AppArmor | Minimal stable servers, upstream base for slim Docker images |
| **RHEL / Rocky / Alma** (RPM lineage) | **RHEL 10.3** / **9.9** | `glibc` / `systemd` | `dnf` / `rpm` | SELinux (Enforcing) | Banks, government, regulated enterprises, FIPS compliance, Image Mode (`bootc`) |
| **Amazon Linux 2023** (RPM lineage) | AL2023 | `glibc` / `systemd` | `dnf` / `rpm` | SELinux (Permissive/custom) | AWS-tuned EC2/ECS/EKS compute nodes with deterministic package-repo locking |
| **Alpine Linux** (Independent) | **3.25.1** | `musl` / OpenRC | `apk` | Minimal (seccomp/grsec optional) | Ultra-small container images (~5–8 MB), sidecars, edge proxies |

> **Legacy vs. Modern Shift — `glibc` vs. `musl` Pitfall for Java & AI Engineers:**  
> Alpine uses `musl libc` instead of GNU `glibc`. Many Python ML wheels (`torch`, `numpy`, `scipy`, CUDA bindings) ship `manylinux` binaries compiled against `glibc`; installing them on Alpine triggers slow source compilation or silent runtime crashes. DNS resolution edge cases also differ under `musl`. Use **Debian-slim** or **Ubuntu/Distroless** for Python/AI and JVM workloads unless you explicitly validate `musl` builds.

> **Modern Shift — RHEL 10 Image Mode (`bootc`):**  
> Traditional servers mutate in place via `apt`/`dnf`. RHEL 10 introduced container-native **Image Mode** (`bootc`), letting teams build, scan, sign, and roll back the entire OS image through container registries and GitOps workflows—bridging Linux administration (Phase 01) directly with immutable container platforms (Phases 09, 13, and 15).

### C. Checking OS & Kernel Identity

```bash
# Always inspect the exact OS release, kernel, architecture, and init system first
cat /etc/os-release
uname -srmo
ps -p 1 -o comm=
dpkg --print-architecture 2>/dev/null || rpm --eval '%{_arch}' 2>/dev/null || uname -m
```

- `/etc/os-release` is the standardized, distro-agnostic source of truth (prefer it over legacy `lsb_release` or `/etc/redhat-release`).
- `ps -p 1 -o comm=` confirms whether PID 1 is `systemd` (or `init`/OpenRC/container entrypoint like `java`/`tini`).

---

## 1.2 Linux Architecture: Kernel Space, User Space, and System Calls (Topics 3–4)

### A. Fundamentals

CPU architectures enforce **hardware privilege rings** (`Ring 0` supervisor/kernel mode vs. `Ring 3` unprivileged user mode on `x86_64`, or `EL1`/`EL0` on `arm64`). This isolation stops a buggy Spring Boot service or crashing Python script from corrupting another process's memory or writing raw blocks to disk.

- **User space (`Ring 3`):** Shells, JVM, Python interpreter, Nginx, `systemd` daemons, `glibc`. Cannot directly touch hardware or kernel memory.
- **System Call Interface (SCI):** Controlled gate (e.g., `syscall` instruction on `x86_64`) enabling user space to request kernel services (`openat`, `read`, `write`, `clone`, `mmap`, `futex`, `socket`, `epoll_wait`).
- **Kernel space (`Ring 0`):** Process scheduler (**EEVDF** / `sched_ext`), virtual memory manager, Virtual File System (**VFS**), network stack (TCP/IP, Netfilter/`nftables`), device drivers (NVMe, NIC, GPU), **cgroups v2**, **namespaces**, and **LSM** hooks (AppArmor/SELinux).

### B. Architecture Diagram

```mermaid
flowchart TB
    subgraph US["User Space (Ring 3 / EL0 — Unprivileged)"]
        APP["Applications: Java 25 JVM / Python FastAPI / Nginx / Bash"]
        LIB["Standard Libraries: glibc or musl / OpenSSL / CUDA Runtime"]
        SYS["System Daemons: systemd (PID 1) / sshd / journald / chronyd"]
        APP --> LIB
        SYS --> LIB
    end

    SCI["System Call Interface (SCI) — syscall / sysenter trap + LSM Security Checks"]
    LIB --> SCI
    APP -. "Direct syscall (rare, e.g. Go runtime)" .-> SCI

    subgraph KS["Kernel Space (Ring 0 / EL1 — Privileged)"]
        SCHED["CPU Scheduler (EEVDF + sched_ext BPF)"]
        MM["Memory Mgmt (Virtual Memory / Page Cache / OOM)"]
        VFS["VFS Layer (ext4 / XFS / OverlayFS / procfs / sysfs)"]
        NET["Network Stack (Sockets / TCP-IP / nftables / eBPF)"]
        ISO["Container Primitives (Namespaces / cgroups v2)"]
        DRV["Device Drivers (NVMe / VirtIO / NIC / GPU)"]
        VFS --> DRV
        NET --> DRV
    end

    SCI --> SCHED
    SCI --> MM
    SCI --> VFS
    SCI --> NET
    SCI --> ISO

    subgraph HW["Hardware / Hypervisor"]
        CPU["CPU / Cores / NUMA"]
        RAM["DRAM / HBM"]
        DISK["NVMe / SSD / EBS"]
        NIC["NIC / SmartNIC"]
        GPU["GPU / TPU (AI Nodes)"]
    end

    SCHED --> CPU
    MM --> RAM
    DRV --> DISK
    DRV --> NIC
    DRV --> GPU
```

#### Syscall Execution Flow (Example: Spring Boot reading `application.yml`)

```mermaid
sequenceDiagram
    participant App as "Spring Boot (JVM)"
    participant Lib as "glibc"
    participant K as "Linux Kernel (VFS + LSM)"
    participant PC as "Page Cache / NVMe"

    App->>Lib: FileInputStream open & read
    Lib->>K: openat(AT_FDCWD, "/opt/nexus/config/application.yml", O_RDONLY)
    K->>K: Resolve dentry & inode, check DAC (rwx) + LSM (AppArmor/SELinux)
    K-->>Lib: Return file descriptor (fd=42)
    Lib->>K: read(42, buf, 4096)
    alt Page Cache Hit
        K->>PC: Copy bytes from RAM Page Cache to user buffer
    else Page Cache Miss
        K->>PC: Issue NVMe block read (process sleeps in state D)
        PC-->>K: DMA transfer complete + IRQ wakes process
    end
    K-->>Lib: Return byte count read
    Lib-->>App: Buffer populated (JVM continues in Ring 3)
```

> **Performance Insight:** Context-switching from Ring 3 to Ring 0 and back is cheap individually (tens to hundreds of nanoseconds) but costly at millions of syscalls per second. That is why high-throughput systems (Nginx, Kafka, Netty, Redis) minimize syscalls via `epoll`, `sendfile` (zero-copy), memory-mapped I/O (`mmap`), or **`io_uring`**.

### C. Observing Kernel Interactions

```bash
# Inspect live kernel ring buffer (hardware, drivers, OOM kills, AppArmor denials)
sudo dmesg -T --level=err,warn | tail -n 30

# Trace syscalls made by a command (great for debugging "file not found" or slow startup)
strace -f -e trace=openat,stat,connect ls /etc/hosts 2>&1 | head -n 25

# Check loaded kernel modules (e.g., overlay, br_netfilter, nvidia)
lsmod | head -n 20

# View kernel boot parameters
cat /proc/cmdline
```

---

## 1.3 Shell, Terminal, TTY, and PTY (Topic 5)

### A. Fundamentals

Beginners conflate **terminal**, **TTY/PTY**, and **shell**—separating them makes SSH bugs, Docker `-it` flags, and hang-ups crystal clear:

| Component | Role | Examples |
| :--- | :--- | :--- |
| **Terminal Emulator** | GUI/client program rendering characters, colors, and sending keystrokes | Windows Terminal, iTerm2, Alacritty, Kitty, VS Code terminal |
| **TTY / PTY** | Kernel teletype / pseudo-terminal device pair mediating line editing, echo, signals (`Ctrl+C` → `SIGINT`) | `/dev/tty1` (console), `/dev/pts/0` (SSH/terminal tab) |
| **Shell** | User-space command interpreter parsing syntax, expanding variables, spawning pipelines, running scripts | GNU **Bash** (5.3/5.2), `zsh`, `dash` (`/bin/sh` on Ubuntu/Debian), `ash` (Alpine) |

> **Why `/bin/sh` != `/bin/bash` Matters in CI/CD & Docker:**  
> On Ubuntu and Debian, `/bin/sh` is a symlink to **`dash`** (fast POSIX shell *without* arrays, `[[ ]]`, `pipefail`, or brace expansion). Scripts using Bash features with `#!/bin/sh` work on RHEL (where `/bin/sh` points to `bash`) and **break mysteriously on Ubuntu, Debian, and Alpine (`ash`)**. Always use `#!/usr/bin/env bash` for Bash scripts.

### B. Checking Shell Type and Standard Streams

Every Linux process inherits three standard file descriptors:
- `fd 0` — **`stdin`** (standard input)
- `fd 1` — **`stdout`** (standard output)
- `fd 2` — **`stderr`** (standard error)

```bash
# Confirm your active shell, PTY, and /bin/sh target
echo "Shell: $SHELL | Running: $BASH_VERSION"
tty
ls -l /bin/sh
```

---

## 1.4 The Linux Filesystem Hierarchy (FHS 3.0 + Modern `/usr` Merge) (Topic 6)

### A. Fundamentals

Unlike Windows drive letters (`C:\`, `D:\`), Linux mounts every storage device, network share, and virtual kernel interface into **one unified inverted tree** rooted at `/`.

```mermaid
flowchart TD
    ROOT["/ (Root Filesystem)"]
    ROOT --> BIN["/bin -> /usr/bin (Merged)"]
    ROOT --> SBIN["/sbin -> /usr/sbin (Merged)"]
    ROOT --> LIB["/lib -> /usr/lib (Merged)"]
    ROOT --> ETC["/etc (Host Config Files)"]
    ROOT --> USR["/usr (Read-only Vendor Binaries & Libs)"]
    ROOT --> VAR["/var (Mutable Data: logs, spool, container layers)"]
    ROOT --> OPT["/opt (Self-contained Apps: NexusFlow, JDK, agents)"]
    ROOT --> HOME["/home (User Dirs) & /root (Root Home)"]
    ROOT --> TMP["/tmp (World-writable Temp — often tmpfs)"]
    ROOT --> RUN["/run (Runtime Ephemeral State — tmpfs)"]
    ROOT --> SRV["/srv (Site Service Data)"]
    ROOT --> BOOT["/boot (Kernel, initrd, GRUB/EFI)"]
    ROOT --> VIRT["Virtual FS: /proc, /sys, /dev"]

    VAR --> VLOG["/var/log (Logs & journald)"]
    VAR --> VLIB["/var/lib (PostgreSQL, Docker, kubelet, apt)"]
    VAR --> VCACHE["/var/cache (Package caches)"]
```

| Path | Purpose | Persistence | Operational / Security Note |
| :--- | :--- | :--- | :--- |
| `/etc` | System & daemon configuration text files | Persistent | Back up; manage with Ansible (Phase 05); never store large binaries here |
| `/usr` | Vendor-installed binaries, libraries, docs | Persistent | **Modern `/usr`-merge:** `/bin`, `/sbin`, `/lib`, `/lib64` are symlinks into `/usr/*` on Ubuntu 24.04/26.04, Debian 13, and RHEL 10 |
| `/opt` | Third-party / org apps (`/opt/nexus-toolkit`, `/opt/jdk`) | Persistent | Keeps custom deployments cleanly separated from OS package manager paths |
| `/var/log` | Application, auth, kernel, and persistent `journald` logs | Persistent | Separate partition in production prevents runaway logs from crashing `/` |
| `/var/lib` | Stateful daemon data (PostgreSQL, Docker, containerd, kubelet) | Persistent | Size aggressively or attach dedicated EBS/NVMe volumes (Phase 11) |
| `/tmp` | Temporary files (cleaned periodically; mode `1777`) | Volatile/Cleaned | Mount `noexec,nosuid,nodev` when apps do not unpack native `.so` files there (check JVM/Python edge cases!) |
| `/run` | PID files, UNIX sockets (`docker.sock`, `systemd`), ephemeral state | `tmpfs` (RAM) | Cleared on every reboot; replaces legacy `/var/run` |
| `/proc` | **Virtual (`procfs`):** live kernel & process introspection | Kernel RAM | Not on disk; `df` ignores it; `cat /proc/meminfo`, `/proc/<pid>/environ` |
| `/sys` | **Virtual (`sysfs`):** kernel objects, devices, cgroups v2, CPU/NUMA | Kernel RAM | `/sys/fs/cgroup` drives container resource limits |
| `/dev` | **Virtual (`devtmpfs`):** block/char device nodes (`/dev/nvme0n1`, `/dev/null`, `/dev/nvidia0`) | Kernel RAM | Writing to `/dev/nvme0n1` directly overwrites raw disk blocks! |

---

## 1.5 File and Directory Operations, Inodes, and Links (Topic 7)

### A. Internal Mechanics: Inodes, Dentries, Hard Links vs. Symbolic Links

A Linux **filename does not live inside the file**. A directory is simply a special table mapping human-readable **names → inode numbers**. The **inode** stores metadata (file type, mode/permissions, owner UID, group GID, size, timestamps `mtime`/`ctime`/`atime`, link count, and pointers to disk data blocks).

```mermaid
flowchart LR
    D1["Directory Entry: app.log -> Inode 482910"] --> IN["Inode 482910 (uid=1001, mode=0640, links=2)"]
    D2["Directory Entry: app-hard.log -> Inode 482910"] --> IN
    IN --> BLK["Data Blocks on ext4/XFS"]
    SYM["Symlink: current -> /opt/nexus/releases/v1.4.2 (Inode 482999)"] -. "Stores target path string" .-> TARGET["/opt/nexus/releases/v1.4.2"]
```

| Property | Hard Link (`ln src dst`) | Symbolic Link (`ln -s src dst`) |
| :--- | :--- | :--- |
| **Points to** | Same **inode number** | Target **pathname string** |
| **Cross filesystems?** | **No** (inodes are per-filesystem) | **Yes** |
| **Link directories?** | **No** (blocked to prevent filesystem cycles) | **Yes** |
| **If original name deleted** | Data survives until **link count = 0 AND open fd count = 0** | Becomes a **dangling/broken symlink** |
| **Classic DevOps use** | Atomic deduplicated backups (`rsync --link-dest`) | Atomic zero-downtime release switches (`current -> releases/v2.1.0`), `/etc/systemd/system` enables |

> **Classic Production Gotcha — "I deleted a 40 GB log file and `df -h` is still 100% full!":**  
> Deleting (`unlink`) removes the directory entry, dropping the link count to `0`, **but the kernel frees blocks only after every process holding an open file descriptor closes it**. Fix by truncating (`: > /var/log/huge.log`) or signaling the daemon to reopen logs (`systemctl reload nginx` / `logrotate`), or locating open-deleted files via `sudo lsof +L1`.

### C. Essential Daily Operations

```bash
# 1. Inspect inode numbers and link counts
ls -lia /etc/hosts

# 2. Safe recursive find + null-delimited xargs (handles spaces/newlines in filenames!)
find /var/log -type f -name '*.log' -mtime +7 -size +10M -print0 | xargs -0 -r ls -lh

# 3. Redirections: stdout (1), stderr (2), discard, combine, append
curl -fsS http://127.0.0.1:8080/health > /tmp/health.json 2> /tmp/health.err
grep -rn "ERROR" /var/log/syslog > /tmp/errors.txt 2>&1

# 4. Atomic directory sync preserving permissions, symlinks, timestamps (dry-run first!)
rsync -avz --delete --dry-run /opt/nexus/config/ /var/backups/nexus-config/

# 5. Compressed archive (gzip) preserving permissions, with explicit inspect before extract
tar -czf nexus-config-2026-12-23.tar.gz -C /opt/nexus config
tar -tzf nexus-config-2026-12-23.tar.gz
```

---

## 1.6 Permissions, Ownership, Special Bits, ACLs, and LSMs (Topic 8)

### A. POSIX DAC Model (Discretionary Access Control)

Every inode carries three permission triads—**User/Owner (`u`)**, **Group (`g`)**, **Others (`o`)**—plus three special mode bits (**SUID**, **SGID**, **Sticky**).

| Bit | Octal | Meaning on a **File** | Meaning on a **Directory** |
| :--- | :---: | :--- | :--- |
| `r` (read) | `4` | Read file bytes | List filenames (`ls`) — **not** metadata without `x` |
| `w` (write) | `2` | Modify file bytes | Create, rename, or **delete** files inside (even read-only files!) |
| `x` (execute) | `1` | Run binary (or script if `r` also set) | Traverse/enter (`cd`) and access inodes inside |
| **SUID** (`u+s`) | `4000` | Run with **file owner's EUID** (e.g., `/usr/bin/passwd`, `/usr/bin/sudo`) | Ignored |
| **SGID** (`g+s`) | `2000` | Run with file group's EGID | **New files inherit the directory's group** (essential for shared team dirs!) |
| **Sticky** (`+t`) | `1000` | Ignored | Only file owner, dir owner, or `root` can delete/rename inside (e.g., `/tmp` is `1777`) |

**Common Production Modes:**
- `0600` — SSH private keys, `.env` secrets, credentials
- `0640` — App configs readable by owner (`root`) and service group (`nexusapp`), blocked for others
- `0644` — World-readable public config/static files
- `0700` — `~/.ssh`, private service directories
- `0750` — Service bin/config dirs (`root:nexusapp`)
- `2770` — Shared team/group workspace with SGID inheritance

**`umask` Calculation:**  
The kernel starts new files at `0666` (no execute bit by default) and new directories at `0777`, then masks off bits set in `umask`:
- `umask 0022` → files `0644`, dirs `0755` (standard default)
- `umask 0027` → files `0640`, dirs `0750` (hardened enterprise server default)
- `umask 0077` → files `0600`, dirs `0700` (strict secret/backup scripts)

### C. ACLs, Extended Attributes, and LSM Preview (AppArmor vs. SELinux)

When classic `u:g:o` cannot express "give user `auditor` read-only access to `/var/log/nexus` without changing group ownership", use **POSIX ACLs**:

```bash
# Grant read+traverse ACL to an auditor user on existing and future files (default ACL)
sudo setfacl -R -m u:auditor:rX /var/log/nexus
sudo setfacl -d -m u:auditor:rX /var/log/nexus
getfacl /var/log/nexus

# Make a critical file immutable (even root cannot delete until chattr -i!)
sudo chattr +i /etc/nexus/license.key
lsattr /etc/nexus/license.key

# Audit dangerous SUID/SGID binaries across the filesystem
sudo find / -xdev \( -perm -4000 -o -perm -2000 \) -type f 2>/dev/null | sort
```

> **Defense in Depth — DAC vs. MAC (LSMs):**  
> Even if a file is `0777`, a **Linux Security Module (LSM)** enforcing **Mandatory Access Control (MAC)** can block access:
> - **AppArmor** (Ubuntu 24.04/26.04, Debian 13): path-based profiles (`sudo aa-status`). Ubuntu 26.04 expands strict enforce modes for core services and unprivileged user namespaces.
> - **SELinux** (RHEL 9/10, Fedora, AL2023): label/type-based policies (`getenforce`, `ls -Z`, `ausearch -m avc`). Never run `setenforce 0` permanently in production—fix the label (`restorecon -Rv` / `semanage fcontext`).

---

## 1.7 Users, Groups, PAM, and Least-Privilege `sudo` (Topic 9)

### A. Identity Files & Mechanics

| File | Mode | Contents |
| :--- | :--- | :--- |
| `/etc/passwd` | `0644` | `username:x:UID:GID:comment:home:shell` (`x` means hash lives in shadow) |
| `/etc/shadow` | `0640` (`root:shadow`) | Password hash (`$y$` yescrypt on modern Ubuntu/Debian, `$6$` SHA-512), aging rules, `!`/`*` locked |
| `/etc/group` | `0644` | `groupname:x:GID:member1,member2` |
| `/etc/gshadow` | `0640` | Group passwords and admins |

**UID Ranges (Ubuntu/Debian convention; RHEL reserves `<1000` for system accounts):**
- `0` — `root` (superuser; bypasses DAC checks unless restricted by capabilities/LSMs)
- `1–999` — System/service accounts (`sshd`, `www-data`, `systemd-journal`, `nexusapp`) — created with **`/usr/sbin/nologin`** and no interactive password
- `1000+` — Regular human accounts (default `UID_MIN 1000` in `/etc/login.defs`)

### C. Creating Hardened Service & Human Accounts

```bash
# 1. Non-interactive system account for an application daemon (e.g., Spring Boot)
sudo groupadd --system nexusapp
sudo useradd --system \
  --gid nexusapp \
  --home-dir /opt/nexus \
  --no-create-home \
  --shell /usr/sbin/nologin \
  --comment "NexusFlow Application Service Account" \
  nexusapp

# 2. Human ops engineer account with dedicated group and locked password (SSH key only)
sudo useradd --create-home --shell /bin/bash --groups nexusops --comment "SRE Engineer" alice
sudo passwd -l alice   # Disable password login; enforce Ed25519 SSH key

# 3. Scoped least-privilege sudo drop-in (NEVER edit /etc/sudoers directly!)
sudo visudo -f /etc/sudoers.d/20-nexus-ops
# Contents:
#   %nexusops ALL=(root) /usr/bin/systemctl status nexus-*, /usr/bin/journalctl -u nexus-*
# Validate syntax safely before closing your root session:
sudo visudo -cf /etc/sudoers.d/20-nexus-ops

# 4. Inspect effective identity, UID/GID, groups, and allowed sudo commands
id alice
sudo -l -U alice
```

> **Security Warning — Never Use `chmod 777` or `NOPASSWD: ALL` as Shortcuts:**  
> Giving an application account `sudo` privileges or setting `chmod -R 777 /opt/nexus` converts a minor application RCE into instant full-host root compromise. Also watch **GTFOBins** escapes: allowing `sudo /usr/bin/vim`, `sudo /usr/bin/less`, or `sudo /usr/bin/find` grants an interactive root shell just as surely as `ALL`.
