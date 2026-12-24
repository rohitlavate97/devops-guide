# Phase 09 — Docker and Container Engineering

> **Verified Phase 09 Baseline (December 2026):**  
> **Runtime:** Docker Engine `v29+` / BuildKit (`# syntax=docker/dockerfile:1.7`) / Compose Spec (**no obsolete `version:` key**)  
> **Stack Images:** `eclipse-temurin:25-jre-alpine` | `postgres:18-alpine` (**data dir moved to `/var/lib/postgresql`!**) | `redis:8.2-alpine` (or **Valkey**) | `apache/kafka:4.2.0` (**KRaft — zero ZooKeeper**) | `nginx:1.30-alpine`  
> **Companion Project:** `projects/phase-09-docker-stack/`

---

## 9.1 Fundamentals: Containers vs. VMs & Linux Kernel Primitives

A container is **not** a lightweight virtual machine—it is a normal Linux host process isolated by kernel features you mastered in Phase 01:

| Isolation Dimension | **Virtual Machine (Hypervisor)** | **Container (OCI / Docker / containerd)** |
| :--- | :--- | :--- |
| **Kernel** | Dedicated guest OS kernel per VM | **Shared host Linux kernel** |
| **Boot Time** | Seconds to minutes | **Milliseconds to ~1 second** |
| **Isolation Primitives** | Hardware virtualization (`KVM`/`VT-x`) | **Namespaces** (`pid`, `net`, `mnt`, `ipc`, `uts`, `user`, `cgroup`) + **cgroups v2** + **seccomp/AppArmor/SELinux** |
| **Overhead** | GBs of duplicate OS RAM | MBs (process memory + page cache) |
| **Blast Radius** | Strong VM boundary | Weaker if privileged/root — enforce non-root + `cap_drop: [ALL]`! |

### Internal Docker Architecture

```mermaid
flowchart LR
    CLI["docker CLI / Compose"] --> DAEMON["dockerd (API, images, networks, volumes)"]
    DAEMON --> CTND["containerd (lifecycle, snapshots, pulls)"]
    CTND --> SHIM["containerd-shim-runc-v2"]
    SHIM --> RUNC["runc (OCI runtime: sets namespaces/cgroups v2/seccomp)"]
    RUNC --> PROC["Container Process (UID 10001, read-only rootfs)"]
    DAEMON -. "Buildx" .-> BK["BuildKit (parallel DAG, cache/secret mounts, SBOM)"]
```

## 9.2 Images, Copy-on-Write Layers, BuildKit & Multi-Stage Builds

1. **Image Layers (OverlayFS):** Every `RUN`, `COPY`, and `ADD` creates an immutable content-addressed layer identified by SHA-256 digest. At runtime, OverlayFS stacks read-only `lowerdir` layers beneath a thin writable `upperdir`—meaning deleting a 500 MB file in a *later* `RUN` layer **never shrinks the image**; clean caches in the same `RUN` instruction!
2. **Cache Ordering:** Put rarely changing layers (`pom.xml`, `pyproject.toml`, `package-lock.json`) **before** `COPY src ./src` so code edits never bust dependency download layers.
3. **Multi-Stage Builds:** Compile in a heavy SDK image (`maven:3.9.16-eclipse-temurin-25`, ~700 MB) and copy *only* the final executable JAR into a minimal runtime image (`eclipse-temurin:25-jre-alpine`, ~180 MB) — shrinking attack surface (zero compilers/curl/Maven in prod!) and pull latency!
4. **BuildKit Advantages:** Parallel independent stages, **`--mount=type=cache,target=/root/.m2`** (persistent host build cache *never* baked into image layers!), **`--mount=type=secret`** (build-time private tokens *never* persisted in `docker history`!), and native **SBOM + SLSA provenance** flags (`--sbom=true --provenance=mode=max`).

> [!WARNING]
> **Critical PostgreSQL 18 Breaking Change:** Official `postgres:18` Docker images changed the default `PGDATA` layout and `VOLUME` mount target to **`/var/lib/postgresql`** (versioned subdirectory inside it — **NOT** `/var/lib/postgresql/data`!). Mounting an old `/var/lib/postgresql/data` path fails initialization or silently loses versioned upgrades.

> [!NOTE]
> **Apache Kafka 4.2.0 KRaft Mode:** Apache Kafka 4.x completely removed ZooKeeper. Single-node and cluster Compose stacks must set `KAFKA_PROCESS_ROLES`, `KAFKA_CONTROLLER_QUORUM_VOTERS`, and a valid base64 UUID `CLUSTER_ID`.

## 9.3 Volumes, Bind Mounts, Networking & Compose Spec

- **Storage Choices:** Use **named volumes** (`pg_data`, `kafka_data`) for database state (managed lifecycle, safe permissions); use **bind mounts** (`./nginx/default.conf:/etc/nginx/conf.d/default.conf:ro`) for local config/dev hot-reload; use **`tmpfs`** (`/tmp`, `/var/cache/nginx`) for ephemeral writes on **`read_only: true`** hardened containers!
- **Network Segmentation:** Never put databases on the same flat bridge as public proxies! NexusFlow splits Compose into **`edge-net`** (`nginx` ↔ `order-service`) and **`data-net` (`internal: true`)** (`order-service` ↔ `postgres`, `redis`, `kafka`) so even a compromised Nginx container has **zero network route** to Postgres or Kafka!
- **Compose Spec Hygiene:** Drop the obsolete top-level `version: "3.8"` field; bind local ports to **`127.0.0.1:8080:8080`** (never accidental `0.0.0.0` exposure on laptops/bastions!); pair **`depends_on: { condition: service_healthy }`** with real `healthcheck` probes.
- **Registries:** Always promote immutable **digests (`@sha256:...`)** or commit-SHA tags (`sha-abc1234`)—**never `:latest`** in production!
