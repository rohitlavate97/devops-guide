#!/usr/bin/env python3
"""Offline security & 2026 spec validator for Phase 09 Docker stack."""

from __future__ import annotations

import re
import sys
from pathlib import Path


def validate(root: Path) -> list[str]:
    errors: list[str] = []
    df = (root / "Dockerfile.spring").read_text(encoding="utf-8")
    if df.count("FROM ") < 2:
        errors.append("Dockerfile.spring: expected multi-stage build (>= 2 FROM)")
    if "USER 10001:10001" not in df:
        errors.append("Dockerfile.spring: must run as explicit numeric non-root USER 10001:10001")
    if "--mount=type=cache" not in df:
        errors.append("Dockerfile.spring: missing BuildKit cache mount")
    if "MaxRAMPercentage" not in df:
        errors.append("Dockerfile.spring: missing JVM MaxRAMPercentage container tuning")
    if "HEALTHCHECK" not in df:
        errors.append("Dockerfile.spring: missing HEALTHCHECK instruction")

    dc = (root / "docker-compose.yml").read_text(encoding="utf-8")
    if re.search(r"^version:\s*", dc, re.M):
        errors.append("docker-compose.yml: remove obsolete top-level 'version:' field")
    if "/var/lib/postgresql/data" in dc:
        errors.append("docker-compose.yml: postgres:18 mounts /var/lib/postgresql, NOT /var/lib/postgresql/data!")
    if "zookeeper" in dc.lower():
        errors.append("docker-compose.yml: Kafka 4.2 runs KRaft without ZooKeeper")
    for token in ("postgres:18-alpine", "redis:8.2-alpine", "apache/kafka:4.2.0", "nginx:1.30-alpine", "cap_drop: [ALL]", "no-new-privileges:true", "internal: true", "CLUSTER_ID:"):
        if token not in dc:
            errors.append(f"docker-compose.yml: missing required token '{token}'")

    if not (root / ".dockerignore").is_file():
        errors.append("Missing .dockerignore")
    return errors


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    errs = validate(root)
    if errs:
        print("FAILED Docker validation:", file=sys.stderr)
        for e in errs:
            print(f"  - {e}", file=sys.stderr)
        return 1
    print("OK: Dockerfile multi-stage/non-root + Compose v2 (PG18, Redis 8.2, Kafka 4.2 KRaft, Nginx 1.30) checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
