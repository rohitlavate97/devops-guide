#!/usr/bin/env python3
"""Offline policy validator for Phase 13 Argo CD / Kustomize / Rollouts project."""

from __future__ import annotations

import sys
from pathlib import Path


def validate(root: Path) -> list[str]:
    errors: list[str] = []
    proj = (root / "argocd/appproject-nexusflow.yaml").read_text(encoding="utf-8")
    if "clusterResourceWhitelist: []" not in proj:
        errors.append("appproject-nexusflow.yaml: restrict clusterResourceWhitelist")

    appset = (root / "argocd/applicationset-envs.yaml").read_text(encoding="utf-8")
    for token in ("prune: true", "selfHeal: true", "ServerSideApply=true", "project: nexusflow"):
        if token not in appset:
            errors.append(f"applicationset-envs.yaml: missing '{token}'")

    for env in ("dev", "staging", "prod"):
        if not (root / f"kustomize/overlays/{env}/kustomization.yaml").is_file():
            errors.append(f"Missing Kustomize overlay for {env}")

    roll = (root / "rollouts/order-service-rollout.yaml").read_text(encoding="utf-8")
    if "kind: Rollout" not in roll or "setWeight: 10" not in roll or "runAsNonRoot: true" not in roll:
        errors.append("order-service-rollout.yaml: missing Canary steps or non-root context")
    return errors


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    errs = validate(root)
    if errs:
        print("FAILED GitOps validation:", file=sys.stderr)
        for e in errs:
            print(f"  - {e}", file=sys.stderr)
        return 1
    print("OK: Argo CD v3.6.7 AppProject, ApplicationSet, Kustomize overlays, and Canary Rollout checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
