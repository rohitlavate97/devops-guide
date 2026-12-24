# Phase 09 (Part 2) — Container Security, Scanning, Optimization & Troubleshooting

## 9.4 Hardening & Supply-Chain Scanning (Topics 15–19)

Every container running inside NexusFlow satisfies **8 non-negotiable production controls** (which map directly onto Kubernetes Pod Security Standards `restricted` in Phase 12):

1. **Non-root UID/GID (`USER 10001:10001`):** Avoids UID `0` container-breakout risk and matches K8s `runAsNonRoot: true`.
2. **Minimal Base & `.dockerignore`:** Exclude `.git`, `.env`, `target/`, `node_modules/`, and `*.pem` so secrets never accidentally enter the build context or layer tarballs!
3. **`read_only: true` + `tmpfs`:** Blocks attackers from dropping web shells or mutating binaries at runtime.
4. **`cap_drop: [ALL]`:** Strips Linux capabilities (`NET_RAW`, `SYS_ADMIN`, `SYS_PTRACE`), adding back only what a process strictly requires (e.g., `NET_BIND_SERVICE` only when binding `< 1024`).
5. **`security_opt: ["no-new-privileges:true"]`:** Prevents SUID binary privilege escalation inside the container.
6. **Resource Limits & JVM Awareness:** Set memory limits (`768M`) and pass **`-XX:MaxRAMPercentage=75.0 -XX:+ExitOnOutOfMemoryError`** so the JVM respects cgroup v2 RAM boundaries instead of allocating blindly against host RAM and triggering exit `137`!
7. **Vulnerability Scanning (`Trivy v0.77.0`):** Gate CI with `trivy image --exit-code 1 --severity HIGH,CRITICAL --ignore-unfixed <image>`; rebuild weekly even with zero code changes to pick up base-image OpenSSL/musl/glibc patches!
8. **Image Signing & SBOM:** Generate CycloneDX/SPDX SBOMs during Buildx and sign with **Cosign `v3.1.7`** (expanded in Phase 15).

## 9.5 Trade-Off Analysis: Base Images & Build Tools

| Choice | Footprint | Debugging Ergonomics | CVE Surface | Best Use Case |
| :--- | :--- | :--- | :--- | :--- |
| **Debian Slim (`-slim`)** | ~80–220 MB | High (`apt`, standard `glibc`) | Medium | Python ML/AI wheels (PyTorch/NumPy/CUDA love `glibc`!) |
| **Alpine (`musl`)** | ~15–180 MB | Medium (`apk`, BusyBox) | Low | Go, Rust, Nginx, Java JRE (`eclipse-temurin:25-jre-alpine`) |
| **Distroless / Chainguard** | ~2–50 MB | Minimal (no shell — use ephemeral debug containers!) | **Lowest** | Regulated FinTech & production microservices |

> [!TIP]
> **Avoid Alpine for heavy Python ML/AI images:** Compiling NumPy/PyTorch/SciPy against `musl libc` breaks prebuilt `manylinux` wheels, inflates CI build times from 30 seconds to 20 minutes, and can introduce subtle C-extension segfaults. Use **Debian Slim** or official CUDA/PyTorch bases for AI services!

## 9.6 Production Container Troubleshooting Playbook

| Symptom | Root Cause | Diagnostic Command | Fix |
| :--- | :--- | :--- | :--- |
| **Exit code `137`** | **OOM Killer** (cgroup v2 RAM limit exceeded) or `SIGKILL` | `docker inspect <id> --format '{{.State.OOMKilled}}'` | Raise memory limit, tune JVM `MaxRAMPercentage=75.0`, inspect heap dump |
| **Exit code `143`** | Graceful `SIGTERM` (`docker stop` / rollout drain) | `docker logs --tail 50 <id>` | Normal during deploy; verify graceful drain timeout if requests drop |
| **Exit code `1` immediately** | Bad `ENTRYPOINT` args, missing env var, or Java `BindException` | `docker logs <id>`; verify `SERVER_ADDRESS=0.0.0.0` | Check `.env` interpolation + port/address config |
| **`Permission denied` on volume** | Host directory UID ≠ container `10001` | `ls -ln <host-dir>` | `chown -R 10001:10001` or named volume / `fsGroup` in K8s |
| **Giant image (>1 GB)** | Build cache/SDK left in final image or `.git`/`target` copied | `docker history --human <img:tag>` or `dive` | Multi-stage build + strict `.dockerignore` |
| **Cannot reach `localhost:5432` between containers** | `localhost` refers to *same* container net namespace | `docker network inspect <net>` | Use Compose service DNS name (`postgres:5432`), never `localhost` |
| **Postgres 18 container exits on boot** | Old `/var/lib/postgresql/data` volume path | `docker logs postgres` | Mount named volume at **`/var/lib/postgresql`** |
