#!/usr/bin/env python3
"""Offline static checker for Phase 11 IAM JSON & HA Terraform blueprint.

NOTE: Does NOT replace AWS IAM Access Analyzer `validate-policy`!
"""

from __future__ import annotations

import json
import sys
from pathlib import Path


def validate(root: Path) -> list[str]:
    errors: list[str] = []

    trust = json.loads((root / "iam/ecs-task-execution-trust.json").read_text(encoding="utf-8"))
    cond = trust["Statement"][0].get("Condition", {})
    if "aws:SourceAccount" not in json.dumps(cond):
        errors.append("ecs-task-execution-trust.json: missing aws:SourceAccount confused-deputy guard")

    pol = json.loads((root / "iam/app-secrets-policy.json").read_text(encoding="utf-8"))
    for st in pol["Statement"]:
        actions = st["Action"] if isinstance(st["Action"], list) else [st["Action"]]
        if "*" in actions or "*:*" in actions or "iam:PassRole" in actions:
            if st.get("Resource") == "*":
                errors.append(f"SECURITY: overly permissive wildcard action/resource in {st.get('Sid')}")

    tf = (root / "terraform/ha_stack.tf").read_text(encoding="utf-8")
    for token in ("drop_invalid_header_fields = true", "multi_az                            = true", "publicly_accessible                 = false", "manage_master_user_password         = true", "storage_encrypted                   = true", "deletion_protection                 = true", 'vpc_endpoint_type = "Gateway"', "ELBSecurityPolicy-TLS13-1-2-2021-06"):
        if token not in tf:
            errors.append(f"ha_stack.tf: missing HA/security control '{token}'")
    if tf.count("{") != tf.count("}"):
        errors.append("ha_stack.tf: unbalanced braces")

    return errors


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    errs = validate(root)
    if errs:
        print("FAILED AWS static checks:", file=sys.stderr)
        for e in errs:
            print(f"  - {e}", file=sys.stderr)
        return 1
    print("OK (offline static only — NOT Access Analyzer validated!): IAM JSON + HA TF checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
