# Phase 01 (Part 2) — Processes, CPU, Memory, cgroups v2, and Disk Management

## 1.8 Process Management and Lifecycle (Topic 10)

### A. Fundamentals

A **program** is an inert binary on disk (for example, `/usr/bin/java` or `/usr/bin/python3`). A **process** is a live kernel execution instance possessing its own PID, virtual address space, open file descriptor table, signal handlers, credentials (UID/GID/capabilities), and cgroup/namespace membership.

**How processes are created (`fork` / `clone` + `execve`):**
1. The parent calls `clone()` (modern Linux implementation behind `fork()`) to duplicate itself using **Copy-on-Write (CoW)** memory pages—fast, nearly zero immediate RAM duplication.
2. The child typically calls `execve()` to replace its address space with the target binary.
3. Threads inside a single process (JVM worker threads, Python threads) are created via `clone()` sharing the same virtual address space (`TGID` = PID, distinct `TID` / LWP ID).

### B. Process States & Signal Lifecycle

```mermaid
stateDiagram-v2
    [*] --> Ready: "fork()/clone()"
    Ready --> Running: "EEVDF schedules on CPU"
    Running --> Ready: "Time slice expired / preempted"
    Running --> Sleeping_S: "Wait for event/socket (Interruptible)"
    Sleeping_S --> Ready: "Event arrived or signal"
    Running --> Sleeping_D: "Uninterruptible Disk/NFS I/O"
    Sleeping_D --> Ready: "I/O completed (cannot kill in D!)"
    Running --> Stopped_T: "SIGSTOP / Ctrl+Z"
    Stopped_T --> Ready: "SIGCONT"
    Running --> Zombie_Z: "exit() called; waits for parent wait()"
    Zombie_Z --> [*]: "Parent reaps exit status"
```

| State Code | Name | Operational Meaning |
| :---: | :--- | :--- |
| `R` | Running / Runnable | Executing on CPU or waiting in run queue |
| `S` | Interruptible Sleep | Normal idle wait (socket `epoll`, `sleep`, lock). Responds to signals |
| `D` | Uninterruptible Sleep | Blocked in kernel I/O (NVMe stall, hung NFS mount). **Even `kill -9` waits until I/O resolves!** |
| `T` | Stopped | Suspended by debugger or `SIGSTOP`/`Ctrl+Z` |
| `Z` | Zombie (Defunct) | Dead process consuming **0 RAM/CPU**, only a PID slot until its **parent** calls `wait()`. Fix by restarting/fixing the parent, *not* killing the zombie |

**Critical Signals:**

| Signal | Number | Catchable? | Proper DevOps Usage |
| :--- | :---: | :---: | :--- |
| `SIGHUP` | 1 | Yes | Traditionally terminal hangup; modern daemons (Nginx, `sshd`) **reload config** without dropping connections |
| `SIGINT` | 2 | Yes | Interactive cancel (`Ctrl+C`) |
| `SIGQUIT` | 3 | Yes | Core dump / JVM **thread dump** (`kill -3 <jvm_pid>`) |
| `SIGKILL` | 9 | **No** | Kernel forcefully terminates process immediately — **last resort** (no cleanup, corrupts WAL/locks/in-flight requests) |
| `SIGTERM` | 15 | Yes | Default `kill` signal — triggers **graceful shutdown** (Spring Boot drains requests, closes DB pool) |
| `SIGSTOP` / `SIGCONT` | 19 / 18 | No / Yes | Pause / resume process execution |

### C. Hands-On Process Inspection via `/proc` and CLI Tools

```bash
# 1. Process tree showing PID, PPID, user, state, CPU, RSS, command
ps -eo pid,ppid,user,stat,pcpu,pmem,rss,comm --sort=-pcpu | head -n 15
pstree -ap | head -n 30

# 2. Find zombie processes and their parents
ps -eo pid,ppid,stat,comm | awk '$3 ~ /^Z/'

# 3. Inspect a running process directly via procfs (PID 1 or any service PID)
PID=$(pgrep -xo sshd || echo 1)
cat "/proc/${PID}/status" | grep -E 'Name|State|VmRSS|VmSize|Threads|voluntary_ctxt_switches'
ls -l "/proc/${PID}/fd" | head -n 20        # Open file descriptors (check against limits!)
cat "/proc/${PID}/limits" | grep -E 'open files|processes'

# 4. Find who is holding a port or file open
sudo lsof -iTCP:8080 -sTCP:LISTEN -n -P
sudo ss -tlnp

# 5. Graceful stop first, never jump straight to -9
kill -TERM "${APP_PID}"
# Only if hung past graceful timeout:
# kill -KILL "${APP_PID}"

# 6. CPU scheduling priority (nice range: -20 highest to +19 lowest; default 0)
nice -n 10 tar -czf /var/backups/archive.tar.gz /srv/data
sudo renice -n 15 -p 12345
```

> **AI/Java Engineering Tip:** On a container or VM, sending `kill -3 <java_pid>` prints a full Java thread stack trace without stopping the app—invaluable for deadlocks. For Python FastAPI/Gunicorn/vLLM hangs, `py-spy dump --pid <pid>` (or `SIGUSR1` handler) reveals blocked event-loop frames without restarting inference workers.

---

## 1.9 CPU, Memory, OOM Killer, cgroups v2, and Namespaces (Topic 11)

### A. CPU Scheduling: EEVDF and `sched_ext`

> **Legacy vs. Modern Shift — CFS Replaced by EEVDF:**  
> Older DevOps manuals teach the *Completely Fair Scheduler (CFS)* as the default Linux scheduler. Starting in **Linux 6.6**, **EEVDF** (*Earliest Eligible Virtual Deadline First*) replaced CFS as the default `SCHED_NORMAL` scheduler. EEVDF pairs **eligibility** (tracking fair share lag) with **virtual deadlines**, improving latency responsiveness for interactive workloads, microservices, and request-serving APIs without brittle tuning heuristics. Furthermore, **Linux 6.12** merged **`sched_ext`**, enabling custom BPF-written CPU schedulers (with EEVDF acting as the safe fallback if a BPF scheduler unloads or faults)—available on Debian 13, RHEL 10, and Ubuntu 26.04 LTS.

**Decoding Load Average Correctly:**  
`uptime` prints three exponentially damped moving averages (1, 5, 15 minutes). **Crucially, on Linux, load average counts BOTH runnable CPU tasks (`R`) AND uninterruptible I/O wait tasks (`D`).**
- On a **4-vCPU** host: load `4.0` = ~100% saturated capacity; load `12.0` = 3× overloaded queue (or 8 threads stuck in disk/NFS `D` state!).
- Always pair `uptime` with `vmstat 1 5` (`r` runnable, `b` blocked in D-state, `us`/`sy`/`id`/`wa`/`st` CPU steal on cloud VMs!).

### B. Virtual Memory, Page Cache, Swap, and the OOM Killer

Linux treats **unused RAM as wasted RAM**. It opportunistically caches disk blocks in the **Page Cache** (`buff/cache`). Developers panic seeing `free` = `250 MiB` on a 16 GiB server—**always read `available`, NOT `free`!**

```mermaid
flowchart LR
    PROC["Process Virtual Memory (VSZ)"]
    PROC --> ANON["Anonymous Pages (JVM Heap, Python Objects, Stack)"]
    PROC --> FILE["File-Backed Pages (Shared Libs, mmap'd Model Weights)"]
    ANON --> RAM["Physical RAM"]
    ANON -. "Swap-out under pressure" .-> SWAP["Swap Space (Disk/zram)"]
    FILE --> PC["Kernel Page Cache (Reclaimable!)"]
    PC --> RAM
    RAM --> OOM{"Mem + Swap Exhausted?"}
    OOM -- "Yes (host or cgroup v2)" --> KILL["OOM Killer picks highest oom_score -> SIGKILL (exit 137)"]
```

| Metric | Meaning | Trap to Avoid |
| :--- | :--- | :--- |
| **VSZ** (`VIRT`) | Total *virtual* address reservations (incl. `mmap` and lazy allocations) | Huge VSZ (e.g., 50 GB for a 2 GB Java or LLM process) is normal—not real RAM usage |
| **RSS** (`RES`) | Physical RAM currently resident, **including shared libraries** | Summing RSS across 20 worker processes double-counts shared `.so` pages |
| **PSS** | Proportional Set Size (`private + shared / N`) | Accurate metric for memory sizing multi-worker apps (`/proc/<pid>/smaps_rollup`) |
| **`available`** | Estimate of RAM immediately usable by new apps without swapping | **True headroom metric** shown by `free -h` |

**Memory Pressure, Swap, and `vm.swappiness`:**
- `vm.swappiness` (default `60`, range `0–200` on modern kernels): guides preference for swapping anonymous pages vs. dropping Page Cache. Latency-sensitive databases (PostgreSQL, Redis) and Kubernetes nodes generally minimize/disable disk swap (`vm.swappiness=1` or swap off on K8s unless explicitly configured via `NodeSwap`), while general VMs benefit from a small swapfile or compressed `zram` as an early warning cushion before abrupt OOM kills.
- **OOM Killer (`exit code 137 = 128 + 9`):** Ranks processes via `/proc/<pid>/oom_score`, adjusted by `/proc/<pid>/oom_score_adj` (`-1000` immune to `+1000` kill first). Protect critical daemons (`sshd`, `systemd-journald`) and remember: **inside Docker/Kubernetes, cgroup v2 `memory.max` triggers a cgroup-local OOM kill even when the host still has free RAM.**

### C. Namespaces & cgroups v2 (Your Bridge to Docker & Kubernetes)

Containers are **not** miniature virtual machines. They are ordinary Linux processes wrapped in two kernel features:
- **Namespaces** (what a process can **see**): `pid`, `net`, `mnt`, `ipc`, `uts` (hostname), `user`, `cgroup`, `time`.
- **cgroups v2** (unified hierarchy at `/sys/fs/cgroup` — what a process can **consume**): `cpu.max`, `memory.max`, `memory.high` (soft throttle), `io.max`, `pids.max`, plus **PSI** (*Pressure Stall Information* at `/proc/pressure/{cpu,memory,io}`!).

```bash
# Inspect CPU count, memory headroom, PSI stall metrics, and cgroups v2 hierarchy
nproc
free -h
cat /proc/pressure/memory /proc/pressure/cpu /proc/pressure/io
vmstat 1 5
ls /sys/fs/cgroup | head -n 15

# Spot OOM kills in kernel logs
sudo journalctl -k -g "Out of memory|Killed process" --since "7 days ago"

# Tune swappiness temporarily vs persistently (example for DB/app host)
sudo sysctl -n vm.swappiness
# Persistent: /etc/sysctl.d/90-nexus-memory.conf -> vm.swappiness = 10
```

> **JVM & AI Workload Memory Traps:**  
> 1. **Java 25 JVM:** Total process RSS = `-Xmx` (heap) + Metaspace + Direct ByteBuffers + Thread stacks (`-Xss` × threads) + GC/CodeCache overhead. Size `-Xmx` to ~65–75% of the cgroup/VM memory limit, *never* 100%.  
> 2. **Python / PyTorch / vLLM:** `mmap`-loaded safetensors weights live in **Page Cache**, while pinned host memory + CUDA allocator caches live outside Python's `gc`. Always monitor container/host `memory.current` + `nvidia-smi` together.

---

## 1.10 Disk Management, Filesystems, LVM, and `/etc/fstab` (Topic 12)

### A. Storage Stack Architecture

```mermaid
flowchart TB
    APP["Application I/O (read/write/fsync)"]
    VFS["VFS + Page Cache"]
    FS["Filesystem: ext4 / XFS / btrfs"]
    LVM["LVM Layer: Logical Volume (LV) -> Volume Group (VG) -> Physical Volume (PV)"]
    PART["Partition Table: GPT (UEFI / >2 TiB) or MBR (Legacy <=2 TiB)"]
    DEV["Block Device: /dev/nvme0n1, /dev/sda, /dev/xvda (AWS EBS)"]
    APP --> VFS --> FS --> LVM --> PART --> DEV
```

### E. Filesystem Comparison (`ext4` vs. `XFS` vs. `btrfs`)

| Feature | **ext4** | **XFS** | **btrfs** |
| :--- | :--- | :--- | :--- |
| **Default on** | Ubuntu 24.04/26.04, Debian 13 | RHEL 9/10, CentOS Stream, AL2023 | Fedora / openSUSE / specialized hosts |
| **Shrink online/offline?** | Offline shrink **supported** | **Cannot shrink** (grow only!) | Online shrink supported |
| **Large files / parallel I/O** | Excellent up to tens of TiB | **Best-in-class** high-concurrency metadata & huge datasets | Good; CoW overhead on DB random writes |
| **Snapshots / checksums** | No native (use LVM snapshots) | No native (use LVM snapshots) | Native CoW snapshots & data checksums |
| **Best DevOps fit** | General app servers, root OS | Databases, Kafka logs, ML/data lakes, huge volumes | Dev workstations, backup targets, experimental storage |

> **LVM Advantage in Production:** Using Logical Volume Manager (**PV → VG → LV**) lets you add a new cloud disk (`pvcreate`), fold it into the volume group (`vgextend`), and **expand `/var/lib/postgresql` live with zero downtime** (`lvextend -r -L +50G /dev/vg_data/lv_pg`). Always mount volumes in `/etc/fstab` using **UUIDs** (`blkid`), never `/dev/sdb1`, because device letters can reorder across reboots!

### C. Essential Disk Commands & Safe `/etc/fstab` Editing

```bash
# 1. Inspect topology, partitions, UUIDs, filesystem types, mountpoints
lsblk -o NAME,SIZE,TYPE,FSTYPE,UUID,MOUNTPOINT

# 2. Check byte space AND inode exhaustion (common hidden outage!)
df -hT
df -ih

# 3. Find top directories consuming space (do NOT cross filesystems: -x)
sudo du -xh --max-depth=2 /var | sort -hr | head -n 15

# 4. Monitor disk latency and saturation (from sysstat package)
iostat -xz 1 3

# 5. LVM inspection & live online expansion example (verify VG free space first!)
sudo pvs && sudo vgs && sudo lvs
# sudo pvcreate /dev/nvme2n1
# sudo vgextend vg_data /dev/nvme2n1
# sudo lvextend -r -L +20G /dev/vg_data/lv_varlog

# 6. Safe /etc/fstab entry using UUID + nofail (prevents boot hang if data disk detaches!)
# UUID=12345678-9abc-def0-1234-56789abcdef0  /var/lib/nexus  ext4  defaults,noatime,nofail  0  2
# ALWAYS validate before rebooting:
sudo findmnt --verify --verbose
sudo mount -a
```

> **RAID & Backups Reality Check:** Hardware/software RAID (`mdadm`) protects against **disk failure**, NOT accidental `rm -rf`, ransomware, corruption, or region loss. RAID is **availability**, never a substitute for immutable off-host backups (Phase 04 & 20).

---

*Continue to Part 3 (`systemd`, Package Management, OpenSSH 9.6/10.2, `journalctl` / Chrony, Cron vs. Timers, and Environment Variables).*
