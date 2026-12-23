# Phase 04 (Part 5) — Industry Project 04: NexusFlow Automated Server Maintenance & Backup Toolkit

> **Project Directory:** `projects/phase-04-automation-toolkit/`  
> **Builds On:** Phase 01 (`systemd` timers, `syshealth.sh`, `flock`, `nexusops`), Phase 02 (`api.nexusflow.example` health endpoints), Phase 03 (hooks, PR quality gates)  
> **Verified Baseline:** GNU Bash `5.3.20`, Python `3.12+`–`3.14` (`tomllib` stdlib, zero mandatory deps), `uv 0.13.x`, `ruff 0.17.8`

---

## 1. Business Scenario

**NexusFlow** now stores growing configuration sets, Nginx rulesets, and microservice states across compute nodes. Phase 01 checks host health, but **backups, SHA-256 verification, REST endpoint retries, TLS-expiry tracking, and alert deduplication** still depend on fragile ad-hoc scripts.

## 2. Business Problem

1. Untested backups silently corrupt or stop running altogether without raising an alert.
2. Pruning old backups *before* verifying the newest archive destroys the only recoverable copy.
3. Flaky HTTP `503`/`429` responses page engineers unnecessarily due to zero retry/backoff logic.
4. Repeating alert storms flood Slack during outages (no deduplication cooldown).
5. `yaml.load()` or `subprocess(..., shell=True)` creates RCE vulnerabilities inside ops scripts.

## 3. Project Objectives

Deliver a **hybrid Bash + Python** maintenance platform implementing:
- Safe multi-format config loading (`.toml` stdlib `tomllib`, `.json`, optional `.yaml` via `yaml.safe_load()`).
- Atomic `.tar.gz` backups with `.sha256` manifest, **tar-slip-safe dry-restore verification** (`filter="data"`), and **post-verify retention pruning**.
- REST endpoint probes with **exponential backoff + jitter + `Retry-After`**, plus TLS leaf certificate expiry calculation.
- File-backed **alert deduplication cooldown**.
- `flock` + `timeout` Bash orchestration wrapper firing a **Dead-Man's Switch heartbeat** only when all tasks succeed.

## 4. Functional Requirements

| ID | Requirement | Module |
| :--- | :--- | :--- |
| FR-01 | Parse TOML/JSON/YAML safely without code execution | `nexus_maint/config.py` |
| FR-02 | Atomic backup + `.sha256` + dry-restore + safe post-verify prune + `--dry-run` | `nexus_maint/backup.py` |
| FR-03 | HTTP probe with `429`/`502`/`503`/`504` retry/backoff + TLS days remaining | `nexus_maint/api_probe.py` |
| FR-04 | Alert cooldown deduplication + webhook sender (`--dry-run`) | `nexus_maint/alerting.py` |
| FR-05 | Unified JSON CLI (`backup`, `verify-backup`, `probe`) | `nexus_maint/cli.py` |
| FR-06 | `flock` + `timeout` wrapper + Dead-Man's Switch ping | `bin/run_maintenance.sh` |
| FR-07 | Daily `02:00 UTC` jittered `systemd` timer + sandboxed unit | `systemd/nexus-maintenance.*` |

## 5. Non-Functional Requirements

- **Security:** `shell=False`, `yaml.safe_load()`, tar-slip path-traversal defense (`filter="data"` + resolved-prefix check), `ProtectSystem=strict`, zero secrets in TOML.
- **Reliability:** Atomic temp-file rename (`replace()`), bounded execution timeouts (`300s`/`120s`), `flock -n` overlap prevention, Dead-Man's Switch heartbeat.
- **Maintainability:** Zero mandatory external deps for instant CI/local runs; full `pyproject.toml` ready for `uv`, `ruff`, and `pytest`.

## 6. Technology Selection

- **Bash** handles outer OS locking (`flock`), `timeout`, and heartbeat `curl` (glue layer, < 40 lines!).
- **Python** handles nested TOML/JSON/YAML, HTTP retries, SHA-256 hashing, safe tar extraction, JSON output, and `unittest`/`pytest` coverage.

## 7. Architecture Diagram

```mermaid
flowchart LR
    TMR["systemd Timer (02:00 UTC + 10m jitter, Persistent=true)"] --> SH["bin/run_maintenance.sh (flock -n + timeout)"]
    SH --> CLI["python -m nexus_maint.cli"]
    CFG["config/maintenance.toml (tomllib)"] --> CLI
    CLI --> BAK["backup.py: tar.gz.tmp -> atomic rename -> sha256 -> dry-restore -> prune"]
    CLI --> PRB["api_probe.py: backoff + jitter + Retry-After + TLS expiry"]
    CLI --> ALT["alerting.py: cooldown dedup -> webhook"]
    BAK & PRB -- "exit 0 ONLY" --> HB["Dead-Man's Switch Heartbeat Ping"]
    CLI --> JSON["stdout JSON / stderr JSON logs -> journald"]
```

## 8. Architecture Explanation

- **Atomic Write-Then-Verify-Then-Prune:** Backups write to `.tmp` first, rename atomically to `.tar.gz`, write `.sha256`, extract into a disposable temp directory via `_safe_extract()`, and **only then** prune archives beyond `retention_keep`.
- **Stderr vs. Stdout Discipline:** `logging.basicConfig(stream=sys.stderr)` keeps structured logs off `stdout`, so `python -m nexus_maint.cli probe ... | jq` never breaks.

## 9. Infrastructure Requirements

- Python `3.12+` (targeted for `3.13`/`3.14`), GNU Bash `5.2+`, `flock`/`timeout` (`util-linux`/`coreutils` on Linux), optional `uv 0.13.x` + `ruff 0.17.8` + `PyYAML` + `httpx`.

## 10. Complete Folder Structure

```text
projects/phase-04-automation-toolkit/
├── README.md
├── pyproject.toml
├── config/maintenance.toml
├── bin/run_maintenance.sh
├── nexus_maint/
│   ├── __init__.py
│   ├── config.py
│   ├── backup.py
│   ├── api_probe.py
│   ├── alerting.py
│   └── cli.py
├── systemd/
│   ├── nexus-maintenance.service
│   └── nexus-maintenance.timer
└── tests/
    └── test_maint_toolkit.py
```

## 11. Installation & 12–13. Source/Config Summary

```bash
# Zero-dependency run
cd projects/phase-04-automation-toolkit
python3 -m unittest discover -s tests -v
bash -n bin/run_maintenance.sh

# Modern uv workflow
uv sync --extra yaml --extra http
uv run ruff check . && uv run pytest
```
Full source and config files reside verbatim under `projects/phase-04-automation-toolkit/`.

## 14. Step-by-Step Implementation & 15. Execution Commands

```bash
python3 -m nexus_maint.cli backup --config config/maintenance.toml --dry-run
python3 -m nexus_maint.cli verify-backup --archive /var/backups/nexus/nexus-backup-20261223T020000Z.tar.gz
python3 -m nexus_maint.cli probe --config config/maintenance.toml
DRY_RUN=1 bash bin/run_maintenance.sh config/maintenance.toml
```

## 16. Testing and Validation

Verified offline against **Python 3.12.10** and **GNU Bash 5.3.20**:

```text
test_alert_deduplication_cooldown ... ok
test_api_probe_retries_transient_503_then_succeeds ... ok
test_backup_verify_tamper_detection_and_retention ... ok
test_config_loads_toml_and_json ... ok
Ran 4 tests in 3.006s — OK
BASH_SYNTAX_RC=0 (bin/run_maintenance.sh)
```

## 17. Failure Simulation Drills

1. **Checksum Tamper Test:** Flip 1 character in `.sha256` → `verify-backup` exits `2` (`verified: false`).
2. **Transient 503 Recovery:** Flaky server returns `503` on attempt 1, `200` on attempt 2 → probe succeeds (`attempts: 2`).
3. **Alert Storm Suppression:** Two alerts for same key within 600s → second suppressed cleanly.
4. **Silent Job Death Simulation:** Disable `nexus-maintenance.timer` → Dead-Man's Switch triggers alert after missed window.

## 18. Troubleshooting

- **`Backup verification FAILED — aborting prune!`:** Check disk space (`df -h`), I/O errors (`dmesg -T`), and source permissions—old backups remain intact!
- **`PyYAML is required`:** Install optional extra (`uv add PyYAML`) or switch config to `.toml`/`.json`.
- **Skipped overlapping run:** Inspect stale lock/hung `rsync` process holding `/run/lock/nexus-maint.lock` (`sudo lsof /run/lock/nexus-maint.lock`).

## 19. Security Implementation

- `yaml.safe_load()`, `subprocess(..., shell=False)`, tar-slip defense (`filter="data"` + resolved-path guard), `ProtectSystem=strict` `systemd` unit, zero secrets stored in `maintenance.toml`.

## 20. Performance Optimization

- Streaming 64 KiB SHA-256 reads (`iter(lambda: fh.read(65536), b"")`) handle multi-GB backups with constant RAM.
- Timer jitter (`RandomizedDelaySec=600`) eliminates fleet-wide 02:00 UTC disk/network spikes.

## 21. Cost Analysis

- **Tooling cost:** **$0**. Off-site backup storage cost depends on compressed size & S3 tier (e.g., S3 Standard-IA / Glacier Instant Retrieval — modeled in Phase 11 FinOps).

## 22. Production Deployment Strategy

Deploy across fleets with **Ansible (Phase 05)**, add off-site encrypted upload (`aws s3 cp` + **S3 Object Lock WORM** in Phase 11), and forward JSON logs/metrics to **Prometheus/Loki (Phase 14)**.

## 23. Final Deliverables & 24. Interview Discussion

Deliverables: complete Python package `nexus_maint`, Bash `flock`+`timeout` runner, `pyproject.toml`, `maintenance.toml`, `systemd` unit/timer, and passing unit tests (`4/4 OK`). Highlight in interviews: **3-2-1-1-0 backups**, **verify-before-prune**, **Dead-Man's Switch**, **tar-slip defense**, **exponential backoff + jitter**, and **why Bash wraps Python instead of doing JSON/HTTP itself**.
