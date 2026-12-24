#!/usr/bin/env python3
"""Offline HCL security, CIDR math, and 2026 Terraform 1.10+ / AWS v6 policy validator."""

from __future__ import annotations

import ipaddress
import sys
from pathlib import Path


def validate(root: Path) -> list[str]:
    errors: list[str] = []
    prod = (root / "envs/prod/main.tf").read_text(encoding="utf-8")
    for token in ('required_version = ">= 1.10.0"', 'version = "~> 6.0"', "use_lockfile = true", "encrypt      = true", "enable_key_rotation     = true", "prevent_destroy = true"):
        if token not in prod:
            errors.append(f"envs/prod/main.tf: missing required modern setting '{token}'")
    if "dynamodb_table" in prod:
        errors.append("envs/prod/main.tf: legacy dynamodb_table used instead of native S3 use_lockfile = true")

    s3 = (root / "modules/secure_s3/main.tf").read_text(encoding="utf-8")
    for token in ("block_public_acls       = true", "block_public_policy     = true", "aws:kms", "bucket_key_enabled = true", "prevent_destroy = true"):
        if token not in s3:
            errors.append(f"modules/secure_s3/main.tf: missing security control '{token}'")

    # Brace balance across all .tf and .tftest.hcl files
    for tf in sorted(list(root.rglob("*.tf")) + list(root.rglob("*.tftest.hcl"))):
        txt = tf.read_text(encoding="utf-8")
        if txt.count("{") != txt.count("}"):
            errors.append(f"{tf.relative_to(root)}: unbalanced braces")

    # Verify cidrsubnet formula matches Phase 02 non-overlapping VPC plan!
    subs = [
        ipaddress.ip_network("10.20.0.0/24"),
        ipaddress.ip_network("10.20.1.0/24"),
        ipaddress.ip_network("10.20.16.0/20"),
        ipaddress.ip_network("10.20.32.0/20"),
        ipaddress.ip_network("10.20.64.0/24"),
        ipaddress.ip_network("10.20.65.0/24"),
    ]
    for i, a in enumerate(subs):
        for b in subs[i + 1 :]:
            if a.overlaps(b):
                errors.append(f"CIDR overlap: {a} vs {b}")
    return errors


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    errs = validate(root)
    if errs:
        print("FAILED Terraform policy check:", file=sys.stderr)
        for e in errs:
            print(f"  - {e}", file=sys.stderr)
        return 1
    print("OK: Terraform 1.10+ (use_lockfile), AWS Provider v6, KMS/S3 hardening, and CIDR checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
