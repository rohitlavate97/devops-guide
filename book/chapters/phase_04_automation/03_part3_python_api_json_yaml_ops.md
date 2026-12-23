# Phase 04 (Part 3) — Python for DevOps, REST APIs, JSON/YAML, Backups, and Monitoring

## 4.5 Python Scripting for DevOps (Topic 14)

### A. Modern Python Ecosystem (`uv` `0.13.x`, `ruff` `0.17.8`, Python `3.14` / `3.13`)

Once automation involves **nested JSON/YAML, REST APIs, retries, checksums, concurrency, or unit tests**, **Python** replaces Bash decisively. Use **`uv`** (Astral) for reproducible, lightning-fast environments and lockfiles (`uv.lock`), plus **`ruff`** for sub-second linting and formatting:

```bash
uv init nexus-ops-cli && uv python pin 3.13
uv add httpx PyYAML
uv add --dev pytest ruff
uv run ruff check . && uv run pytest
```

**DevOps Python Golden Rules:**
1. **`subprocess.run([...], shell=False, check=True, timeout=60)`** — **NEVER** pass untrusted strings with `shell=True` (command injection!).
2. **`pathlib.Path`** over brittle string path concatenation.
3. **Explicit timeouts** on every network, socket, and subprocess call (Python's default HTTP timeout is **`None` — hangs forever!**).
4. **Structured `logging`** (never raw `print` for diagnostics; keep `stdout` strictly for `--json` data).
5. **Type hints + `argparse` + `--dry-run`** + clean exit codes (`0/1/2/3`).

## 4.6 REST API Automation with Retries & Backoff (Topic 15)

Distributed networks fail transiently (`502`, `503`, `504`, `429 Too Many Requests`, socket resets). Production API automation **never** retries blindly in a tight loop—it uses **exponential backoff with jitter**, honors **`Retry-After`**, and retries **only idempotent operations** (or calls carrying an `Idempotency-Key`!):

```python
# Production retry pattern (works with httpx or urllib; stdlib shown in Project 04!)
import random, time
import httpx

RETRYABLE_STATUSES = {429, 502, 503, 504}

def fetch_json_with_retry(url: str, *, retries: int = 3, timeout_s: float = 5.0) -> dict:
    with httpx.Client(timeout=timeout_s, follow_redirects=True) as client:
        for attempt in range(retries + 1):
            try:
                resp = client.get(url)
                if resp.status_code not in RETRYABLE_STATUSES:
                    resp.raise_for_status()
                    return resp.json()
                retry_after = float(resp.headers.get("Retry-After", 0) or 0)
            except (httpx.TimeoutException, httpx.TransportError):
                retry_after = 0.0
                if attempt == retries:
                    raise
            if attempt == retries:
                raise RuntimeError(f"Exhausted retries for {url}")
            delay = max(retry_after, (0.5 * (2 ** attempt)) + random.uniform(0.0, 0.25))
            time.sleep(delay)
```

## 4.7 JSON, TOML, and YAML Processing (Topic 16)

- **Shell JSON:** **`jq`** (`jq -er '.checks.memory.used_pct' health.json` — `-e` exits non-zero on `false`/`null`!).
- **Python TOML (stdlib since 3.11!):** `tomllib.loads(path.read_text("utf-8"))` — zero third-party dependency!
- **Python YAML:** **ALWAYS `yaml.safe_load()`** — **NEVER `yaml.load()`** (arbitrary Python object deserialization RCE!). Note also the **YAML 1.1 "Norway Problem"**: unquoted `NO`, `OFF`, `ON`, `YES` parse as booleans in PyYAML—always quote strings like `"no"`, `"1.10"`, `"on"`!

```bash
# Quick jq recipes every DevOps/AI engineer uses daily
jq -r '.findings[] | "\(.severity)\t\(.key)\t\(.detail)"' ssh_audit.json
jq 'select(.status >= 500) | {ts, uri, upstream, upstream_time}' /var/log/nginx/access.log
```

## 4.8 System Health Checks, Backup Automation, and Monitoring Scripts (Topics 17–19)

### The 3-2-1-1-0 Backup Rule (Industry Gold Standard)
- **3** copies of data (1 primary + 2 backups)
- **2** different storage media/tiers (e.g., local NVMe/LVM + S3 Object Storage)
- **1** off-site / cross-region copy
- **1** immutable / air-gapped copy (S3 Object Lock WORM — ransomware defense!)
- **0** errors on **automated restore verification** (**an untested backup is NOT a backup!**)

**Every Backup Artifact Must Have:**
1. Compressed archive (`.tar.gz` or `pg_dump -Fc` for databases — never tar live DB data files!).
2. Companion **SHA-256 checksum manifest** (`.sha256`).
3. **Retention policy** (e.g., keep 7 daily, 4 weekly, 6 monthly — pruned safely *only after* the new backup passes verification!).
4. **Automated dry-restore check** into a temp dir comparing file counts and SHA-256 digests!

**Monitoring Script Hygiene:** Emit Nagios/Icinga exit codes (`0/1/2/3`), deduplicate noisy alerts (suppress repeat alerts for a cooldown window), check **TLS certificate expiry days** (`< 21` warn, `< 7` crit), and include exact remediation hint links in every alert payload.
