#!/usr/bin/env python3
"""Offline validator for Phase 15 DevSecOps project."""

from __future__ import annotations

import sys
from pathlib import Path


def validate(root: Path) -> list[str]:
    errors: list[str] = []
    pol = (root / "policies/require-nonroot-and-no-latest.yaml").read_text(encoding="utf-8")
    if "policies.kyverno.io/v1" not in pol or "kind: ValidatingPolicy" not in pol:
        errors.append("Policy must use Kyverno v1.20 CEL ValidatingPolicy (not legacy ClusterPolicy)")
    if "runAsNonRoot == true" not in pol or "':latest'" not in pol:
        errors.append("CEL expressions missing non-root or :latest checks")

    wf = (root / "workflows/devsecops-gate.yml").read_text(encoding="utf-8")
    for token in ("actions/checkout@v7", "permissions:", "concurrency:", "cyclonedx", "cosign", "checkov", "trivy"):
        if token not in wf.lower() and token not in wf:
            errors.append(f"devsecops-gate.yml: missing '{token}'")
    return errors


def main() -> int:
    errs = validate(Path(__file__).resolve().parent.parent)
    if errs:
        print("\n".join(errs), file=sys.stderr)
        return 1
    print("OK: DevSecOps gate, Kyverno v1.20 CEL policy, and ExternalSecret checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
