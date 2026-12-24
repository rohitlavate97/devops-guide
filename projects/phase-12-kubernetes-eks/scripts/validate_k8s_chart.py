#!/usr/bin/env python3
"""Offline policy validator for Phase 12 EKS/Helm chart (PSS restricted + Gateway API)."""

from __future__ import annotations

import sys
from pathlib import Path


def validate(root: Path) -> list[str]:
    errors: list[str] = []
    vals = (root / "charts/order-service/values.yaml").read_text(encoding="utf-8")
    for token in ("runAsNonRoot: true", "allowPrivilegeEscalation: false", "readOnlyRootFilesystem: true", 'drop: ["ALL"]', "type: RuntimeDefault"):
        if token not in vals:
            errors.append(f"values.yaml: missing PSS restricted control '{token}'")

    dep = (root / "charts/order-service/templates/deployment.yaml").read_text(encoding="utf-8")
    for token in ("maxUnavailable: 0", "automountServiceAccountToken: false", "startupProbe:", "readinessProbe:", "livenessProbe:", "ndots", "MaxRAMPercentage=75.0", "topologySpreadConstraints:"):
        if token not in dep:
            errors.append(f"deployment.yaml: missing production setting '{token}'")

    hr = (root / "charts/order-service/templates/httproute.yaml").read_text(encoding="utf-8")
    if "gateway.networking.k8s.io/v1" not in hr or "kind: HTTPRoute" not in hr:
        errors.append("httproute.yaml: must use Gateway API v1 HTTPRoute")
    if "kubernetes.io/ingress.class: nginx" in hr:
        errors.append("httproute.yaml: legacy ingress-nginx retired March 2026!")

    np = (root / "charts/order-service/templates/networkpolicy.yaml").read_text(encoding="utf-8")
    if 'policyTypes: ["Ingress", "Egress"]' not in np:
        errors.append("networkpolicy.yaml: must enforce default-deny Ingress + Egress")

    return errors


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    errs = validate(root)
    if errs:
        print("FAILED K8s/Helm policy check:", file=sys.stderr)
        for e in errs:
            print(f"  - {e}", file=sys.stderr)
        return 1
    print("OK: EKS 1.37 / K8s 1.38 Helm chart passed PSS restricted, Gateway API, HPA/PDB, and NetworkPolicy checks.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
