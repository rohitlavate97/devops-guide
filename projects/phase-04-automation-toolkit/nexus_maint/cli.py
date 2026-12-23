"""Unified CLI entry point for NexusFlow Phase 04 maintenance & backup automation."""

from __future__ import annotations

import argparse
import json
import logging
import sys
from pathlib import Path

from .api_probe import probe_endpoint
from .backup import create_backup, verify_backup
from .config import load_config


def configure_logging() -> None:
    logging.basicConfig(
        stream=sys.stderr,
        level=logging.INFO,
        format='{"ts":"%(asctime)s","level":"%(levelname)s","msg":"%(message)s"}',
        datefmt="%Y-%m-%dT%H:%M:%SZ",
    )


def main(argv: list[str] | None = None) -> int:
    configure_logging()
    parser = argparse.ArgumentParser(prog="nexus-maint")
    sub = parser.add_subparsers(dest="command", required=True)

    p_bak = sub.add_parser("backup", help="Create, verify, and prune backups")
    p_bak.add_argument("--config", required=True)
    p_bak.add_argument("--dry-run", action="store_true")

    p_ver = sub.add_parser("verify-backup", help="Verify SHA-256 and dry-restore a backup archive")
    p_ver.add_argument("--archive", required=True)

    p_probe = sub.add_parser("probe", help="Probe configured REST endpoints with retries")
    p_probe.add_argument("--config", required=True)

    args = parser.parse_args(argv)

    if args.command == "backup":
        cfg = load_config(args.config)
        b = cfg["backup"]
        res = create_backup(
            [Path(p) for p in b["source_dirs"]],
            Path(b["backup_dir"]),
            retention_keep=int(b.get("retention_keep", 7)),
            verify_restore=bool(b.get("verify_restore", True)),
            dry_run=args.dry_run,
        )
        print(json.dumps({
            "archive": str(res.archive_path),
            "sha256": res.sha256,
            "file_count": res.file_count,
            "size_bytes": res.size_bytes,
            "restore_verified": res.restore_verified,
            "pruned_count": len(res.pruned),
        }))
        return 0

    if args.command == "verify-backup":
        ok, count = verify_backup(Path(args.archive))
        print(json.dumps({"archive": args.archive, "verified": ok, "restored_files": count}))
        return 0 if ok else 2

    if args.command == "probe":
        cfg = load_config(args.config)
        m = cfg.get("monitoring", {})
        results = [
            probe_endpoint(
                ep["name"],
                ep["url"],
                expected_status=int(ep.get("expected_status", 200)),
                timeout_s=float(m.get("timeout_seconds", 5.0)),
                max_retries=int(m.get("max_retries", 2)),
            ).to_dict()
            for ep in m.get("endpoints", [])
        ]
        all_ok = all(r["ok"] for r in results)
        print(json.dumps({"ok": all_ok, "results": results}))
        return 0 if all_ok else 2

    return 3


if __name__ == "__main__":
    raise SystemExit(main())
