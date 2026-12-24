# Phase 09 — Docker and Container Engineering

> **Verified Phase 09 Baseline (December 2026):**  
> **Docker Engine:** **v29+** (containerd image store default, BuildKit, Compose Spec — **no `version:` field!**)  
> **Stack Images:** **Eclipse Temurin 21/25**, **PostgreSQL 18** (`VOLUME /var/lib/postgresql`!), **Redis 8.2** (or **Valkey**), **Apache Kafka 4.2.0** (KRaft, ZooKeeper-free!), **NGINX 1.30**  
> **Companion Project:** `projects/phase-09-docker-stack/`

---

## 9.1 Containers vs. VMs & Docker Architecture (Topics 1–5)

A **VM** virtualizes hardware with its own guest OS kernel (hundreds of MB–GB, seconds to boot). A **container** is a standard **Linux process** sharing the host kernel, isolated via **namespaces** (`pid`, `net`, `mnt`, `ipc`, `uts`, `user`, `cgroup`) and bounded by **cgroups v2** (Phase 01!).

```mermaid
flowchart LR
    CLI["docker CLI / Compose / Buildx"] --> D["dockerd (Docker Engine v29+)"]
    D --> CD["containerd (Image pull, snapshots, lifecycle)"]
    CD --> SHIM["containerd-shim-runc-v2 (reaps PID 1, preserves stdio on restart)"]
    SHIM --> RUNC["runc (OCI runtime -> Linux namespaces + cgroups v2 + seccomp)"]
    RUNC --> C1["Container Process (Java / Python / Postgres)"]
```

- **OCI Images:** Immutable tar layer stack indexed by **content-addressable SHA-256 digests** (`@sha256:...`).
- **PID 1 Signal Gotcha:** Running `sh -c "java ..."` swallows `SIGTERM`—always use **`EXEC` JSON array form** (`ENTRYPOINT ["java", "-jar", "/app/app.jar"]`) or `tini` so graceful shutdown works!

## 9.2 Dockerfiles, Layers, Multi-Stage Builds & BuildKit (Topics 6–8, 14–15)

- **Layer Cache Order:** Place slow-changing steps (`pom.xml` + `mvn dependency:go-offline`) *before* `COPY src ./src`!
- **Always add `.dockerignore`** (exclude `.git`, `target/`, `__pycache__/`, `.env`, `*.pem`, `*.key`)—prevents leaking secrets into build contexts and speeds builds drastically!
- **Multi-Stage Builds:** Compile in a heavy SDK image (`maven:3.9.16-eclipse-temurin-21`), copy *only* the JAR into a minimal hardened runtime image (`eclipse-temurin:21-jre-alpine` or Debian-slim/Distroless)—cutting image size from **700 MB → ~180 MB** and slashing CVE surface!
- **BuildKit Power Features:**
  - `RUN --mount=type=cache,target=/root/.m2 mvn -B package` (persistent cache across builds, zero layer bloat!)
  - `RUN --mount=type=secret,id=npm_token ...` (secret never baked into `docker history`!)
  - `RUN --mount=type=ssh ...` (private Git deps without copying SSH keys!)

## 9.3 Volumes, Networking, Compose & Registries (Topics 9–13)

- **Named Volumes** (Docker-managed, DB persistence) vs. **Bind Mounts** (host path, dev hot-reload) vs. **`tmpfs`** (in-RAM secrets/read-only container `/tmp`).
- **User-Defined Bridge Networks:** Provide **embedded DNS service discovery** (`postgres:5432`, `redis:6379`, `kafka:9092`)—the default `bridge` lacks DNS! Isolate `frontend-net` from `backend-net` so Nginx never talks directly to PostgreSQL!
- **Critical 2026 Breaking Image Changes:**
  - **PostgreSQL 18:** `VOLUME` moved from `/var/lib/postgresql/data` → **`/var/lib/postgresql`** (`PGDATA=/var/lib/postgresql/18/docker`)!
  - **Apache Kafka 4.2.0:** ZooKeeper completely removed—runs strictly in **KRaft** mode requiring **`CLUSTER_ID`**.
  - **Redis 8 vs. Valkey:** Valkey (Linux Foundation) serves as the fully open-source drop-in alternative to Redis.
