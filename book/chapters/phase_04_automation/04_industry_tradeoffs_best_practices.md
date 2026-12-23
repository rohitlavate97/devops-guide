# Phase 04 (Part 4) — Automation Best Practices, Industry Context, and Trade-Offs

## 4.9 Automation Best Practices (Topic 20)

1. **Idempotency:** Running a script 1 time or 10 times produces the **same final state** with zero duplicates or failures.
2. **`--dry-run` by default for destructive ops:** Show what *would* be deleted, restarted, or rotated before executing.
3. **Blast-radius caps:** Refuse to delete `> 50%` of backups or restart all replicas simultaneously; never run unchecked `rm -rf "${DIR}/"` (guard with `${DIR:?}`!).
4. **Secretless/externalized auth:** Read tokens from env vars or `0600` files (later AWS IAM/OIDC/Vault — Phases 07, 11, 15).
5. **Fail closed & loud:** Never swallow errors with `2>/dev/null || true` on critical steps.
6. **Test offline with fixtures & mocks:** Every automation repo deserves CI checks (`bash -n`, `shellcheck`, `ruff`, `pytest`/`unittest`).
7. **Automate the proven manual runbook** — *"automating a broken process just produces broken systems faster."*

## 4.10 Industry-Level Application (Section D)

| Org / Context | Typical Bash/Python Automation |
| :--- | :--- |
| **Startups** | Hybrid Bash + Python `systemd` timers: health probes, backups to S3, TLS expiry alerts, Slack webhooks |
| **SaaS** | Python CLI tools (`typer`/`argparse` + `httpx`) automating tenant provisioning, DB snapshots, incident bundles |
| **FinTech** | Signed, peer-reviewed, immutable audit-logged automation with dual-control approvals & WORM backup verification |
| **Cloud-Native** | Container entrypoints (short Bash), Kubernetes init/CronJob scripts (Python), graduating fleet config to Ansible (Phase 05) & Terraform (Phase 10) |
| **AI / ML Teams** | Python dataset validation, nightly eval runners, token/cost budget watchdogs, automated prompt-regression API probes |

## 4.11 Trade-Off Analyses (Section E)

### E.1 Bash vs. Python vs. Go vs. Ansible

| Dimension | **Bash 5.3** | **Python 3.13/3.14** | **Go** | **Ansible (Phase 05)** |
| :--- | :--- | :--- | :--- | :--- |
| **CLI orchestration** | **Best** | Good | Good | Best for multi-host idempotent state |
| **JSON/YAML & REST APIs** | Painful (`jq`/`curl` soup) | **Best** | Excellent | Good via modules |
| **Testing & types** | Hard | **Very strong** (`pytest`/`ruff`) | **Best** (compile-time!) | Molecule |
| **Distribution** | Pre-installed on Linux | Needs Python/venv/`uv` | **Single static binary** | Control node only (SSH agentless) |
| **Max comfortable size** | ~150 lines | Thousands of lines | Very large systems | Large multi-node fleets |

**Rule of Thumb:** Use **Bash** for thin OS glue (< ~150 lines); **Python** for APIs, backups, JSON/YAML, data, and testable CLIs; **Go** for high-concurrency shipped binaries/K8s operators; **Ansible** whenever configuring > 3 Linux servers consistently!

### E.2 `uv` vs. `pip`/`venv` vs. `Poetry`
- **`uv` (0.13.x):** 10–100× faster installs, unified Python version pinning + lockfile + venv + script runner (`uv run`). Default recommendation for new 2026 Python DevOps & AI projects.
- **`pip` + `venv`:** Zero extra install; fine inside ultra-minimal containers or legacy CI.
- **`Poetry`:** Mature lockfiles/publishing; slower than `uv`, still common in existing repos.

## 4.12 Production Best Practices Checklist (Section G)

- [ ] Scripts start with `#!/usr/bin/env bash` + `set -Eeuo pipefail` (Bash) or `argparse` + timeouts + `shell=False` (Python).
- [ ] All config loaded safely (`KEY=VALUE` / `json` / `tomllib` / `yaml.safe_load()` — zero `source`/`eval`/`yaml.load`).
- [ ] `flock` + `timeout` wrap every scheduled maintenance job; UTC timezone everywhere.
- [ ] **3-2-1-1-0 backup rule** enforced with SHA-256 manifest + **automated restore verification** before pruning old backups!
- [ ] Dead-Man's Switch heartbeat monitors silent job death.
- [ ] Alert payloads deduplicated with cooldowns and redacted logs.
