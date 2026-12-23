# Phase 04 (Part 6) — Practical Exercises and Interview Preparation

## 4.13 Hands-On Practical Exercises (Section H)

### Beginner Exercises
1. **Parameter Expansion Lab:** Rewrite a Bash script replacing `basename`, `dirname`, and `sed` suffix stripping with pure `${var##*/}`, `${var%/*}`, and `${var%.tar.gz}` expansions.
2. **Exit-Code Contracts:** Write a Bash script checking if a file exists and contains `"READY"`; return `0` (ready), `1` (missing keyword), `2` (usage error), and `3` (file missing).
3. **TOML vs. JSON Querying:** Use `jq` on `syshealth.sh --json` output and Python `tomllib` on `maintenance.toml` to extract nested keys without string splitting.
4. **Safe Subprocess Refactor:** Convert an unsafe `subprocess.run(f"ls {user_input}", shell=True)` snippet into `shell=False` list form and verify `; echo PWNED` is treated as a literal filename, not executed!

### Intermediate Exercises
5. **Add `Retry-After` Unit Test:** Extend `test_maint_toolkit.py` with a mock server returning HTTP `429` + `Retry-After: 0` before `200`, asserting retry succeeds on attempt 2.
6. **Check TLS Expiry Against Real HTTPS:** Call `api_probe.check_tls_days_remaining("https://example.com")` and print WARN (`< 21d`) or CRIT (`< 7d`).
7. **Implement Atomic Write Helper in Python:** Write a helper using `tempfile.NamedTemporaryFile(dir=dest.parent, delete=False)` + `os.replace()` guaranteeing readers never observe partial JSON state files.
8. **`flock` Overlap Drill:** Run two concurrent executions of a `sleep 10` job wrapped in `flock -n /tmp/test.lock` and prove the second exits cleanly immediately without running in parallel.

### Advanced Exercises
9. **Backup Restore Automation Drill:** Extend `backup.py` to support optional AES/GPG encryption before off-site upload, verify decryption + SHA-256 + file-by-file content hash match in a clean temp directory.
10. **Dead-Man's Switch Integration:** Wire `bin/run_maintenance.sh` to a local HTTP heartbeat collector that alerts if no ping arrives within 15 seconds when a backup intentionally fails.
11. **Tar-Slip Negative Security Test:** Craft an in-memory `tarfile` containing `../../evil.txt` and prove `_safe_extract()` raises `ValueError` instead of writing outside `dest`!
12. **CI Workflow Bridge:** Add a `ruff check` + `pytest` job running `projects/phase-04-automation-toolkit` inside a PR workflow copy using `actions/checkout@v7` and `uv`.

---

## 4.14 Interview Preparation (Section I)

### Fundamental Questions
**Q1. What is the difference between `${VAR:-default}` and `${VAR:?message}` in Bash?**  
*Answer:* `${VAR:-default}` substitutes a fallback value when `VAR` is unset or empty. `${VAR:?message}` immediately prints `message` to `stderr` and aborts the script—essential before destructive commands like `rm -rf "${BUILD_DIR:?}"/*`.

**Q2. Why should you NEVER use `yaml.load()` in Python or `subprocess.run(..., shell=True)` with dynamic input?**  
*Answer:* Unsafely configured `yaml.load()` can instantiate arbitrary Python objects (Remote Code Execution). `shell=True` invokes `/bin/sh -c`, turning characters like `;`, `|`, or `$(...)` inside inputs into shell command injection. Always use **`yaml.safe_load()`** and **`shell=False`** with an argument list.

**Q3. Why is `stdout` vs. `stderr` separation critical in DevOps CLI tools?**  
*Answer:* Keeping structured machine output (`--json`) on `stdout` and human/diagnostic logs on `stderr` lets tools compose safely in Unix pipelines (`tool --json | jq '.ok'`) without log lines corrupting JSON parsing.

### Intermediate Questions
**Q4. Explain the `3-2-1-1-0` backup strategy.**  
*Answer:* **3** copies, **2** distinct media/storage tiers, **1** off-site/off-region copy, **1** immutable/air-gapped copy (ransomware WORM protection), and **0** errors verified by automated restore tests.

**Q5. Why must API retries use exponential backoff with jitter instead of immediate fixed retries?**  
*Answer:* During partial outages, synchronized immediate retries amplify load into a **thundering herd / retry storm**, knocking recovering backends straight back down. Exponential backoff doubles delay per attempt, **jitter** randomizes clients apart, and honoring **`Retry-After`** respects server rate limits (`429`/`503`).

**Q6. What is a "tar-slip" vulnerability, and how do you prevent it in Python?**  
*Answer:* Malicious archives containing `../../etc/cron.d/pwn` entries overwrite files outside the extraction target. Prevent it by passing **`filter="data"`** (Python 3.12+) AND verifying every member's resolved destination path stays inside `dest.resolve()`.

### Advanced & Scenario-Based Questions
**Q7. Scenario: A critical nightly DB backup cron job failed silently for 3 weeks because someone deleted its entry during a server rebuild. How do you prevent this class of failure permanently?**  
*Answer:* Pair every critical periodic job with a **Dead-Man's Switch** heartbeat monitor (expected success ping every 24h; page immediately on *absence* of ping!), version-control schedules via Ansible/IaC (Phases 05 & 10) instead of manual `crontab -e`, and require automated restore drills on a schedule!

**Q8. Scenario: Your Python monitoring script hung for 14 hours on a single stalled endpoint, blocking all remaining checks. Root cause and fix?**  
*Answer:* Python HTTP libraries (`urllib`, `requests`) default to **no timeout (`None`)**! Always pass explicit connect/read timeouts, wrap outer batch jobs in OS `timeout --kill-after=10s`, and isolate independent endpoint probes with bounded concurrency (`ThreadPoolExecutor` / `asyncio`).

**Q9. Scenario: A Bash backup script runs `tar ... && prune_old`, and fills disk halfway through archiving, leaving a truncated `.tar.gz` with a matching filename. How do you harden it?**  
*Answer:* Write to a staging `.tmp` file, atomically rename (`mv`/`replace`) only after `tar` exits `0`, write `.sha256`, verify checksum + dry-restore extraction, and **prune oldest archives only after verification succeeds** (plus refuse to delete below `retention_keep`!).

**Q10. When do you switch from Bash to Python, and when from Python to Go or Ansible?**  
*Answer:* **Bash** for thin OS CLI glue (< ~150 lines); **Python (`uv`/`ruff`/`pytest`)** for APIs, JSON/YAML, retries, backup logic, and AI/ML pipelines; **Go** for fast single-binary distributed tools/K8s operators; **Ansible** for convergent, idempotent configuration across > 3 hosts (Phase 05!).
