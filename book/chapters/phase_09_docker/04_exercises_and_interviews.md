# Phase 09 (Part 4) — Exercises and Interview Preparation

## 9.6 Practical Exercises (Section H)
- **Beginner:** (1) Write a multi-stage Dockerfile comparing single-stage vs multi-stage sizes; (2) test `.dockerignore` excluding `.env` & `.git`; (3) compare `docker compose` default bridge vs user-defined bridge DNS; (4) test `HEALTHCHECK` status transitions.
- **Intermediate:** (5) Bring up `projects/phase-09-docker-stack` and confirm `nginx` cannot ping `postgres` directly (`internal: true` + separate `edge-net`/`data-net`); (6) prove `docker inspect` shows `OOMKilled: true` & exit `137` under a tight `memory: 64M` limit; (7) verify `postgres:18` stores files under `/var/lib/postgresql/18/docker`; (8) create & produce/consume a Kafka 4.2 KRaft topic.
- **Advanced:** (9) Run `trivy image --exit-code 1 --severity HIGH,CRITICAL` and shrink CVEs by moving to Distroless/Wolfi; (10) build multi-arch `amd64/arm64` via Buildx + GHA cache; (11) mount a BuildKit `--mount=type=secret` and confirm `docker history` leaks zero bytes; (12) run rootless Docker/Podman and test `read_only: true` + `cap_drop: [ALL]`.

## 9.7 Interview Preparation (Section I)
1. **Why do containers start in milliseconds vs VMs?** Containers share the host Linux kernel via **namespaces** + **cgroups v2**—no hypervisor boot or duplicate guest kernel.
2. **Why `ENTRYPOINT ["java", ...]` (exec form) instead of shell form?** Shell form wraps the app under `/bin/sh -c`, which often fails to forward `SIGTERM` (`143`), causing Docker to wait 10s and force-`SIGKILL` (`137`) mid-request!
3. **Why does JVM ignore container memory limits without `-XX:MaxRAMPercentage` or container awareness?** Modern JVMs detect cgroup v2, *and* explicitly setting `MaxRAMPercentage=75.0` reserves ~25% headroom for non-heap memory (Metaspace, threads, Direct ByteBuffers), avoiding OOM `137`.
4. **PostgreSQL 18 Docker breaking change?** Official `postgres:18` shifted its `VOLUME` target to `/var/lib/postgresql` with versioned `PGDATA=/var/lib/postgresql/18/docker`—mounting `/var/lib/postgresql/data` breaks upgrades/mounts!
5. **Apache Kafka 4.x major change?** ZooKeeper is completely removed; Kafka runs strictly in **KRaft** metadata mode requiring a **`CLUSTER_ID`**.
6. **Why `read_only: true` + `cap_drop: [ALL]` + numeric `USER 10001`?** Shrinks post-exploit blast radius so compromised apps cannot install binaries, overwrite code, drop SUID files, or abuse Linux capabilities—and matches Kubernetes `restricted` Pod Security Standards (Phase 12!).
