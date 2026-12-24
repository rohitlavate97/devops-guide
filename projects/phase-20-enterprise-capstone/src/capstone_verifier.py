#!/usr/bin/env python3
"""Offline cross-phase verifier for the NexusFlow Enterprise Capstone (Phase 20).

Checks:
  1. All 20 companion project directories exist in this repository.
  2. All 7 platform layers and critical Dec 2026 architecture/security invariants pass.
  3. SLO 30-day error budgets and multi-window burn-rate thresholds are computed.
  4. DR tier RPO/RTO bounds and FinOps savings totals are validated.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

PROJECT_ROOT = Path(__file__).resolve().parent.parent
REPO_ROOT = PROJECT_ROOT.parent.parent
DEFAULT_BLUEPRINT = PROJECT_ROOT / "config" / "platform-blueprint.json"

REQUIRED_LAYERS = ("application", "data", "ai", "devops", "observability", "security", "reliability")


def load_blueprint(path: Path = DEFAULT_BLUEPRINT) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def verify_blueprint(blueprint: dict[str, Any], repo_root: Path = REPO_ROOT) -> list[str]:
    errors: list[str] = []
    layers = blueprint.get("layers", {})

    for layer in REQUIRED_LAYERS:
        if layer not in layers:
            errors.append(f"Missing required platform layer: {layer}")

    # Security & AI controls
    sec = layers.get("security", {})
    if not sec.get("enforce_cosign_verify"):
        errors.append("Security invariant failed: enforce_cosign_verify must be true")
    if sec.get("pss_profile") != "restricted":
        errors.append("Security invariant failed: pss_profile must be 'restricted'")

    ai = layers.get("ai", {})
    controls = ai.get("controls", {})
    for flag in (
        "tenant_acl_filter",
        "prompt_injection_guard",
        "hitl_high_risk_actions",
        "max_steps_budget_cap",
        "tpm_usd_rate_limit",
    ):
        if not controls.get(flag):
            errors.append(f"AI safety invariant failed: {flag} must be true")

    # Modern non-deprecated standards
    app = layers.get("application", {})
    if "ingress-nginx" in app.get("gateway", "").lower():
        errors.append("Deprecated gateway detected: use Kubernetes Gateway API instead of ingress-nginx")
    if "torchserve" in ai.get("ml_serving", "").lower():
        errors.append("Archived server detected: TorchServe was archived Aug 2025")

    devops = layers.get("devops", {})
    if not devops.get("tf_s3_use_lockfile"):
        errors.append("IaC invariant failed: tf_s3_use_lockfile must be true (Terraform >=1.10)")

    # Reliability invariants
    rel = layers.get("reliability", {})
    if not rel.get("immutable_backups"):
        errors.append("Reliability invariant failed: immutable_backups (Object Lock) must be true")
    tier0 = rel.get("dr_tiers", {}).get("tier_0_core", {})
    if tier0.get("rpo_minutes", 999) > 5 or tier0.get("rto_minutes", 999) > 15:
        errors.append("DR invariant failed: tier_0_core must satisfy RPO<=5m and RTO<=15m")

    # Verify all 20 companion projects exist on disk
    projects_dir = repo_root / "projects"
    for proj in blueprint.get("expected_projects", []):
        if not (projects_dir / proj).is_dir():
            errors.append(f"Missing companion project directory: projects/{proj}")
    if len(blueprint.get("expected_projects", [])) != 20:
        errors.append("expected_projects must list exactly 20 phases")

    return errors


def compute_slo_budgets(blueprint: dict[str, Any]) -> list[dict[str, Any]]:
    results: list[dict[str, Any]] = []
    for slo in blueprint["layers"]["reliability"]["slos"]:
        window_minutes = slo["window_days"] * 24 * 60
        error_ratio = 1.0 - slo["target"]
        budget_minutes = round(window_minutes * error_ratio, 2)
        results.append(
            {
                "service": slo["service"],
                "target_pct": round(slo["target"] * 100, 3),
                "budget_minutes": budget_minutes,
                "fast_burn_14_4x_ratio": round(14.4 * error_ratio, 6),
                "slow_burn_6x_ratio": round(6.0 * error_ratio, 6),
            }
        )
    return results


def compute_finops_summary(blueprint: dict[str, Any]) -> dict[str, Any]:
    rows = blueprint["finops_monthly_usd"]
    unopt = sum(v["unoptimized"] for v in rows.values())
    opt = sum(v["optimized"] for v in rows.values())
    savings = unopt - opt
    pct = round((savings / unopt) * 100, 1) if unopt else 0.0
    return {
        "unoptimized_usd": unopt,
        "optimized_usd": opt,
        "monthly_savings_usd": savings,
        "savings_pct": pct,
    }


def main() -> int:
    blueprint = load_blueprint()
    errors = verify_blueprint(blueprint)
    if errors:
        print("CAPSTONE VERIFICATION FAILED:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(f"PASS: {blueprint['platform']} v{blueprint['edition']} ({blueprint['baseline_date']})")
    print(f"Verified 7/7 layers and {len(blueprint['expected_projects'])}/20 companion projects.")
    print("\nSLO 30-Day Error Budgets:")
    for row in compute_slo_budgets(blueprint):
        print(
            f"  - {row['service']}: target={row['target_pct']}% "
            f"budget={row['budget_minutes']}m fast_page_rate>{row['fast_burn_14_4x_ratio']}"
        )

    fin = compute_finops_summary(blueprint)
    print(
        f"\nFinOps Monthly Reference Model: ${fin['unoptimized_usd']:,} -> "
        f"${fin['optimized_usd']:,} (save ${fin['monthly_savings_usd']:,}/mo, {fin['savings_pct']}%)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
