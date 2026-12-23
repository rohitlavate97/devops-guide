# NexusFlow Automated Server Maintenance Toolkit — Phase 04 Project

Hybrid **Bash + Python** maintenance, verified backup (SHA-256 + safe dry-restore + post-verify pruning), REST API retry probe, TLS expiry checker, and deduplicated alerting toolkit.

## Zero-Dependency Verification
```bash
python -m unittest discover -s tests -v
bash -n bin/run_maintenance.sh
```
## Modern `uv` / `ruff` / `pytest` Usage
```bash
uv sync --extra yaml --extra http
uv run ruff check .
uv run pytest
```
