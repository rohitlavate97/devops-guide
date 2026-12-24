#!/usr/bin/env python3
"""Unit tests for the Phase 20 NexusFlow Enterprise Capstone verifier."""

from __future__ import annotations

import copy
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import capstone_verifier as cap  # noqa: E402


class TestEnterpriseCapstone(unittest.TestCase):
    def setUp(self) -> None:
        self.bp = cap.load_blueprint()

    def test_blueprint_and_all_20_projects_pass(self) -> None:
        errors = cap.verify_blueprint(self.bp)
        self.assertEqual(errors, [])

    def test_mutated_blueprint_fails_invariants(self) -> None:
        bad = copy.deepcopy(self.bp)
        bad["layers"]["security"]["enforce_cosign_verify"] = False
        bad["layers"]["ai"]["controls"]["tenant_acl_filter"] = False
        bad["layers"]["application"]["gateway"] = "kubernetes/ingress-nginx"
        bad["layers"]["devops"]["tf_s3_use_lockfile"] = False
        errors = cap.verify_blueprint(bad)
        self.assertEqual(len(errors), 4)

    def test_slo_budgets_and_finops_math(self) -> None:
        slos = {r["service"]: r for r in cap.compute_slo_budgets(self.bp)}
        self.assertEqual(slos["order-billing-api"]["budget_minutes"], 21.6)
        self.assertEqual(slos["ml-inference-api"]["budget_minutes"], 43.2)
        self.assertEqual(slos["llm-gateway"]["budget_minutes"], 216.0)
        self.assertEqual(slos["agent-workflows"]["budget_minutes"], 432.0)

        fin = cap.compute_finops_summary(self.bp)
        self.assertEqual(fin["unoptimized_usd"], 20000)
        self.assertEqual(fin["optimized_usd"], 10900)
        self.assertEqual(fin["monthly_savings_usd"], 9100)
        self.assertEqual(fin["savings_pct"], 45.5)


if __name__ == "__main__":
    unittest.main(verbosity=2)
