# Phase 09 (Part 2) — Health Checks, Resources, Security, Scanning & Troubleshooting

## 9.4 Health Checks, Resources, Security & Scanning (Topics 16–19)

- **JVM Container Sizing:** **Always** set `-XX:MaxRAMPercentage=75.0 -XX:+ExitOnOutOfMemoryError` inside memory-limited containers (leaves ~25% for Metaspace, thread stacks, Direct ByteBuffers—avoids silent exit `137`!).
- **Hardened Container Baseline (carried straight into Kubernetes Phase 12 & 15!):**
  1. Non-root **`USER 10001`** (explicit numeric UID, not just name!).
  2. **`read_only: true`** root filesystem + scoped `tmpfs: [/tmp]`.
  3. **`cap_drop: [ALL]`** + **`security_opt: [no-new-privileges:true]`**.
  4. Never bake `.env`/secrets into `ENV` or `ARG` (visible in `docker inspect` / `docker history`!).
  5. Scan every built image with **Trivy** (`trivy image --exit-code 1 --severity HIGH,CRITICAL <img:tag>`).

## 9.5 Troubleshooting Exit Codes & Diagnostics (Topic 20)

| Exit Code | Root Cause | First Diagnostic Command |
| :---: | :--- | :--- |
| **`137`** | `SIGKILL` — usually **cgroup v2 OOM killer!** | `docker inspect <c> --format '{{.State.OOMKilled}}'` |
| **`143`** | Graceful `SIGTERM` (`docker stop` / rollout) | Normal shutdown (verify app drained in-flight reqs) |
| **`126` / `127`** | Not executable / missing binary (or CRLF `bash\r` / Alpine `musl`!) | `docker run --rm --entrypoint sh <img> -c 'ls -l /app'` |
| **`1`** | App crash (bad env, DB not healthy yet) | `docker compose logs --tail=100 <svc>` |

```bash
docker compose ps
docker stats --no-stream
docker inspect <container> | jq '.[0].State'
trivy image --severity HIGH,CRITICAL nexusflow/order-service:0.2.0
```
