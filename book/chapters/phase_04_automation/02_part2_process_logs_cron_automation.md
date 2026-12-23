# Phase 04 (Part 2) — Process Automation, Log Management, and Scheduled Execution

## 4.2 Process Automation (Topic 11)

Reliable automation controls **concurrency, timeouts, and zombies**:
- **Single-instance locking (`flock`):** Prevents overlapping cron/manual executions from corrupting backups or exhausting CPU.
- **Bounded timeouts (`timeout`):** Wrap hung `curl`, `rsync`, or SSH calls (`timeout --signal=TERM --kill-after=10s 120s rsync ...`) so one wedged server never blocks a fleet job forever.
- **Safe parallel fan-out (`xargs -P`):** Run independent read-only checks across hosts concurrently without writing brittle background-PID logic.

```bash
#!/usr/bin/env bash
# Single-instance backup wrapper with timeout and bounded retention cleanup
set -Eeuo pipefail

LOCK_FILE="/run/lock/nexus-backup.lock"
exec 9>"${LOCK_FILE}"
if ! flock -n 9; then
  printf 'Another backup instance is already running — exiting cleanly.\n' >&2
  exit 0
fi

# Bounded execution timeout (SIGTERM at 300s, SIGKILL 15s later if stuck)
timeout --signal=TERM --kill-after=15s 300s \
  rsync -a --delete /srv/nexus-data/ /var/backups/nexus-stage/
```

## 4.3 Log Management & Structured Automation Logs (Topic 12)

Automation that runs unattended at 03:00 must emit **machine-parseable, correlated, secret-safe logs**:
- **Log to `stderr`, data to `stdout`:** Allows downstream pipes (`tool --json | jq '.status'`) to never choke on `[INFO]` messages.
- **Structured JSON lines (`ts`, `level`, `job`, `run_id`, `duration_ms`, `msg`):** Directly queryable in Loki/CloudWatch/Elasticsearch (Phase 14!).
- **Syslog/journald integration:** Use `logger -t nexus-maint -p local0.info` or `systemd` `StandardOutput=journal`.
- **Redact secrets before logging:** Never dump full HTTP headers (`Authorization:`), DB DSNs, or API tokens into logs!

## 4.4 Cron & `systemd` Timer Automation + Dead-Man's Switch (Topic 13)

```mermaid
flowchart LR
    T["systemd Timer (02:00 UTC + 10m Jitter, Persistent=true)"] --> RUN["Maintenance Wrapper (flock + timeout)"]
    RUN -- "Backup + SHA-256 + Restore Test" --> OK{"Exit 0?"}
    OK -- "Yes" --> PING["Heartbeat URL (Dead-Man's Switch / Healthchecks)"]
    OK -- "No" --> ALERT["Webhook Alert (Slack/PagerDuty, deduplicated)"]
    PING -. "Missed ping > 26h!" .-> PAGE["Alert: Backup SILENTLY Stopped!"]
```

> **Enterprise SRE Lesson — The "Silent Cron Death":**  
> Monitoring only *error alerts* misses the worst failure: **a backup job that stopped running entirely** (deleted crontab, disabled timer, dead host, expired disk mount!). Always pair critical backups with a **Dead-Man's Switch** heartbeat—alert when the *expected success ping does NOT arrive*!

**Cron Hygiene Checklist (when `systemd` timers aren't available):**
1. Define `SHELL=/bin/bash`, explicit `PATH=...`, and `MAILTO=""`.
2. Wrap with **`flock -n`**.
3. Log `stdout`/`stderr` to `logger -t <job>` (or a `logrotate`-managed file).
4. **Always run UTC** across all servers to avoid Daylight Saving Time double-runs or skipped 02:30 backups!
