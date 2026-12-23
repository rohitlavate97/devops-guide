# Phase 01 (Part 7) — Practical Exercises and Interview Preparation

## 1.23 Hands-On Practical Exercises (Section H)

Complete these drills on a **disposable Ubuntu 26.04 LTS or 24.04 LTS lab VM** (Multipass/Vagrant/EC2 snapshot). Record commands, outputs, and verification checks in your engineering lab notebook.

### Beginner Exercises

1. **OS & Kernel Fingerprint:** Capture `/etc/os-release`, kernel version (`uname -srmo`), PID 1 binary, CPU architecture, vCPU count (`nproc`), RAM (`free -h`), and time-sync daemon (`chrony` vs. `systemd-timesyncd`). Write a short explanation of why `/bin/sh` differs between Ubuntu (`dash`) and RHEL (`bash`).
2. **Inode & Hard/Soft Link Lab:** Inside `/tmp/linklab`, create `data.txt`, a hard link `data-hard.txt`, and a symlink `data-sym.txt`. Inspect inodes with `ls -lia`. Delete `data.txt` and prove which link retains the data and which becomes dangling. Explain why a deleted 10 GB open log still holds disk space.
3. **Least-Privilege Account & `umask`:** Create system group `labsvc` and non-login service account `labapp`. Set `umask 0027`, create a file and directory, verify resulting octal modes (`stat -c '%a %n'`), and explain why `0640` / `0750` appeared instead of `0666` / `0777`.
4. **Process & Signal Handling:** Launch `sleep 300 &`, inspect `/proc/$!/status` and `/proc/$!/cmdline`, suspend it (`SIGSTOP`), resume it (`SIGCONT`), then terminate cleanly (`SIGTERM`). Verify exit status `143` (`128 + 15`) when waiting on it.

### Intermediate Exercises

5. **Safe SSH Port Migration under `ssh.socket`:** On an Ubuntu 24.04/26.04 VM, change SSH to listen on port `2222` using **both** `/etc/ssh/sshd_config.d/01-port.conf` and a `systemd` drop-in override on `ssh.socket`. Keep Terminal 1 open, confirm via `sudo ss -tlnp`, verify login from Terminal 2, and run `bin/ssh_hardening_check.sh`. Revert cleanly afterward.
6. **Hardened `systemd` Service + Timer:** Convert a custom Bash probe script into a sandboxed `oneshot` `.service` (`ProtectSystem=strict`, `NoNewPrivileges=true`, `MemoryMax=64M`, `PrivateTmp=true`) triggered every 2 minutes by a `.timer` with `Persistent=true` and `RandomizedDelaySec=15`. Compare its `systemd-analyze security` score before and after hardening.
7. **LVM Live Expansion:** Attach a second 2 GB virtual disk (or loop device in a lab VM), create PV → VG (`vg_lab`) → LV (`lv_data`, 1 GB), format as `ext4`, mount via **UUID + `nofail`** in `/etc/fstab`, validate with `sudo findmnt --verify`, then grow it live to 1.8 GB with `lvextend -r` without unmounting.
8. **Toolkit CI Simulation:** Extend `projects/phase-01-linux-admin-toolkit/tests/test_toolkit.sh` to add a new unit test checking `parse_sshd_effective` ignores lines inside a `Match User backup` block. Run `bash -n` and `shellcheck` (on Linux) and verify exit code `0`.

### Advanced Exercises

9. **Simulate & Diagnose Inode Exhaustion:** Create a 20 MB loop-backed `ext4` image formatted with a tiny inode count (`mkfs.ext4 -N 1024`), mount at `/mnt/inode-lab`, exhaust all inodes with `touch`, verify `df -h` still shows ample free MB while `df -i` hits `100%` and file creation fails with `No space left on device`. Identify the culprit directory using `find` and safely recover.
10. **Deleted-Open-File Outage Drill:** Launch `tail -f` / Python script holding an open write descriptor to `/tmp/big.log` (~100 MB), `rm` the file, prove `df` vs. `du` mismatch, locate the offending PID/FD with `sudo lsof +L1`, truncate safely via `: > /proc/<pid>/fd/<fd>`, and verify blocks return immediately without killing the process.
11. **OOM Killer vs. Cgroup v2 Limit:** Run a memory-allocating Python process inside `systemd-run --unit=oom-lab -p MemoryMax=64M -p MemorySwapMax=0 python3 -c "x = bytearray(128*1024*1024)"`. Verify exit status `137`, inspect `journalctl -k` and `systemctl status oom-lab`, and explain why the host itself stayed healthy.
12. **Break-Fix Boot Recovery & Postmortem:** On a **snapshot-backed disposable VM**, add a deliberately wrong UUID (without `nofail`) to `/etc/fstab`, reboot into emergency mode, diagnose with `journalctl -xb`, remount `/` read-write if needed, fix `/etc/fstab`, validate via `findmnt --verify`, reboot cleanly, and write a 1-page blameless postmortem listing preventive guardrails.

---

## 1.24 Interview Preparation (Section I)

### Fundamental Questions

**Q1. What is the difference between kernel space and user space, and how does an application cross between them?**  
*Answer:* Hardware privilege rings (`Ring 0` vs. `Ring 3` on `x86_64`, `EL1` vs. `EL0` on `arm64`) isolate the kernel from applications. User-space programs (Java JVM, Python, Nginx) cannot touch hardware or arbitrary memory directly; they invoke **system calls** (`openat`, `read`, `clone`, `mmap`, `epoll_wait`) usually through `glibc`/`musl`, triggering a controlled CPU trap into kernel mode where VFS, scheduler, memory, network, and LSM checks execute before returning results to user space.

**Q2. Explain the difference between a hard link and a symbolic link.**  
*Answer:* A hard link is a second directory entry pointing to the **same inode number** (cannot cross filesystems or link directories; data persists until both link count and open file-descriptor count reach `0`). A symlink is a separate inode storing a **target pathname string** (works across filesystems and directories; becomes dangling if the target moves or is deleted).

**Q3. What does `free -h`'s `available` column mean versus `free`?**  
*Answer:* Linux opportunistically fills unused RAM with reclaimable **Page Cache** (`buff/cache`) to accelerate disk I/O. Low `free` RAM is normal and healthy. `available` estimates how much memory new applications can allocate immediately (reclaiming clean caches/slabs) without heavy swapping or invoking the OOM killer.

**Q4. Explain POSIX permissions `2770` and `1777`.**  
*Answer:* `2770` sets **SGID** (`2`) + `rwx` owner + `rwx` group + none others—on a shared directory, newly created files automatically inherit the directory's group instead of the creator's primary group. `1777` sets the **sticky bit** (`1`) + world `rwx` (used on `/tmp`): anyone may create files, but only the file owner, directory owner, or `root` can delete or rename someone else's file.

### Intermediate Questions

**Q5. Why did EEVDF replace CFS in Linux 6.6, and what is `sched_ext`?**  
*Answer:* While CFS balanced proportional CPU fairness using red-black trees and heuristics, it struggled to guarantee crisp latency for mixed interactive/request-serving workloads. **EEVDF** (*Earliest Eligible Virtual Deadline First*) became the default `SCHED_NORMAL` scheduler in Linux 6.6, adding **eligibility lag** and **virtual deadlines** so latency-sensitive tasks preempt cleanly. **Linux 6.12** added **`sched_ext`**, allowing teams to load custom BPF CPU schedulers at runtime with EEVDF serving as the automatic safe fallback if the BPF scheduler faults or unloads.

**Q6. What is the difference between a zombie process (`Z`) and a process in uninterruptible sleep (`D`)? How do you fix each?**  
*Answer:* A **zombie** has already terminated and holds **zero RAM/CPU**—only a PID slot waiting for its parent to reap its exit code via `wait()`. `kill -9` does nothing because it is already dead; you fix or restart its **parent** (`PPID`). A **`D`-state** process is blocked inside kernel space waiting for I/O (stalled disk, hung NFS). Even `SIGKILL` is deferred until the kernel I/O returns or times out; diagnose storage/NFS with `iostat -xz`, `dmesg`, and `/proc/<pid>/wchan`.

**Q7. Why do `chmod 0644` files sometimes still fail with `Permission denied`?**  
*Answer:* Check four things in order: (1) missing execute (`x`) traversal bit on *any* parent directory (`namei -l /path`), (2) **AppArmor** or **SELinux** Mandatory Access Control denial (`aa-status` / `ausearch -m avc`), (3) filesystem mounted read-only (`findmnt` — kernel may remount `ro` after I/O errors), or (4) immutable attribute (`lsattr` showing `i`).

**Q8. Why should you prefer `systemd` timers over `cron` on modern Linux VMs?**  
*Answer:* `systemd` timers offer `Persistent=true` (catches up missed runs after downtime), `RandomizedDelaySec=` (prevents fleet thundering herds), sub-minute precision, automatic non-overlap, built-in cgroup resource limits and sandboxing (`MemoryMax=`, `ProtectSystem=strict`), and unified observability (`systemctl list-timers`, `journalctl -u`). Use `cron` only for legacy or non-`systemd` environments.

### Advanced & Security Questions

**Q9. What changed in OpenSSH 10.0/10.2 compared to older OpenSSH 8.x/9.x releases, and why does it matter for production fleets?**  
*Answer:* OpenSSH 10.0/10.2 (Debian 13 / Ubuntu 26.04) made three major shifts: (1) **complete removal of DSA (`ssh-dss`)**, breaking legacy automation keys; (2) hybrid **post-quantum key exchange (`mlkem768x25519-sha256`)** enabled by default to counter "harvest now, decrypt later" attacks; and (3) privilege-separation split moving pre-authentication parsing into a dedicated **`sshd-auth`** binary (paired with `sshd-session` from 9.8), unloading untrusted pre-auth memory immediately after authentication completes. Also watch banner parsing scripts expecting `OpenSSH_9*` instead of `OpenSSH_10*`.

**Q10. How do Ubuntu 24.04/26.04 `ssh.socket` activation and `50-cloud-init.conf` commonly break SSH hardening?**  
*Answer:* Two classic traps: First, editing `Port 2222` in `/etc/ssh/sshd_config` alone fails because `ssh.socket` controls port binding—you must also override `ListenStream=` in a `ssh.socket` drop-in, run `daemon-reload`, and restart `ssh.socket`. Second, OpenSSH applies **first-match-wins** across `/etc/ssh/sshd_config.d/*.conf`; a cloud-init `50-cloud-init.conf` setting `PasswordAuthentication yes` silently overrides `99-nexus-hardening.conf`! Always prefix hardening drop-ins earlier (`01-`) or clean conflicting files, and verify *effective* values with `sudo sshd -T`.

**Q11. How do cgroups v2 and namespaces relate to Docker and Kubernetes?**  
*Answer:* Containers are regular Linux processes wrapped in **namespaces** (isolating visibility of PIDs, network interfaces, mounts, IPC, UTS hostname, users, cgroups) and **cgroups v2** (unified `/sys/fs/cgroup` enforcing `cpu.max`, `memory.max`, `memory.high`, `io.max`, `pids.max`, and exposing Pressure Stall Information in `/proc/pressure/*`). `systemd` itself uses cgroups v2, which is why applying `MemoryMax=` and `CPUQuota=` in Phase 01 directly builds intuition for Kubernetes `resources.limits` in Phase 12.

### Scenario-Based & Production Troubleshooting Questions

**Q12. Scenario: A production Spring Boot server returns `No space left on device`, alerts fire, yet `df -h` shows `/` is only 58% full. Walk through your exact investigation.**  
*Answer:* First, run `df -ih` to check **inode exhaustion** (millions of tiny temp/session/cache files); if near 100%, identify the top directory using `find / -xdev -printf '%h\n' | sort | uniq -c | sort -rn | head -n 10` and remove files with `find <dir> -type f -delete` (avoiding `rm *` which hits `ARG_MAX`). Second, if inodes are fine, check read-only remounts (`findmnt`), reserved ext4 root blocks (`tune2fs -l`), or quota limits (`repquota -a`), and check `/tmp` / separate mounts (`/var/lib`, `/var/log`) where the write actually occurred!

**Q13. Scenario: Load average jumped from `1.2` to `32.0` on an 8-vCPU host running FastAPI + PostgreSQL, yet `top` shows CPU idle is `84%`. Explain and diagnose.**  
*Answer:* On Linux, load average includes **both runnable (`R`) and uninterruptible I/O sleep (`D`)** processes. High load + high idle CPU points straight to **I/O blocking (disk/NFS saturation or stalled EBS volume)** or heavy lock/device waits. Confirm with `vmstat 1 5` (high `b` and `wa`), `ps -eo pid,stat,wchan,comm | awk '$2 ~ /D/'`, `iostat -xz 1 3` (high `await` / `%util`), and `dmesg -T` for NVMe/storage timeouts.

**Q14. Scenario: A container running a Java 25 service with `-Xmx4g` inside a `4Gi` cgroup keeps disappearing every few hours with exit code `137` and no Java stack trace.**  
*Answer:* Exit code `137` = `128 + 9` (`SIGKILL`), almost always the **cgroup v2 OOM killer** (`sudo journalctl -k -g "Memory cgroup out of memory"`). Setting `-Xmx4g` inside a `4Gi` limit leaves **zero room for non-heap JVM memory** (Metaspace, Direct ByteBuffers, thread stacks, GC structures, CodeCache, native libs). Fix by setting `-Xmx2800m` (~65–70% of limit) or raising `MemoryMax=` to `6Gi`, adding `-XX:+ExitOnOutOfMemoryError`, and inspecting native memory tracking (`-XX:NativeMemoryTracking=summary`).

### Architecture Design Question

**Q15. Design a standardized, secure Linux base-image and Day-2 host-operations blueprint for 50 cloud VMs running Spring Boot microservices and Python AI inference services.**  
*Answer:* (1) **Golden OS baseline:** Ubuntu 26.04 LTS (consistent `glibc` for JVM + CUDA/PyTorch) with LVM or dedicated **XFS** data/log volumes mounted via UUID + `nofail` + `noatime`; pin kernel + NVIDIA driver versions on GPU nodes. (2) **Access & identity:** zero inbound port 22 via AWS SSM (or bastion + short-lived SSH CA certs / Ed25519 + `AllowGroups nexusops` + `01-` hardened `sshd_config.d`), non-login system accounts (`nexusapp`, `nexusops`), least-privilege `sudoers.d` aliases. (3) **Service isolation:** sandboxed `systemd` units (`NoNewPrivileges=true`, `ProtectSystem=strict`, `MemoryMax=`, `CPUQuota=`, `SuccessExitStatus=143`) with secret delivery via `0600` files populated from Secrets Manager/Vault. (4) **Observability & automation:** persistent capped `journald`, `chrony` with NTS, `syshealth.sh`/`disk_guard.sh` JSON probes on `systemd` timers (later scraped by Prometheus in Phase 14), redacted `bundle_diag.sh` for incidents, and configuration drift eliminated via Ansible (Phase 05) → Packer/Terraform (Phase 10) → Kubernetes (Phase 12).
