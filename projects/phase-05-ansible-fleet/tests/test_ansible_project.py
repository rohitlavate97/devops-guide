#!/usr/bin/env python3
"""Automated offline unit tests for Phase 05 Ansible Fleet project."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import validate_ansible_repo  # noqa: E402


class TestAnsibleFleetProject(unittest.TestCase):
    def test_repo_passes_static_policy_validator(self) -> None:
        errors = validate_ansible_repo.validate_repo(ROOT)
        self.assertEqual(errors, [], f"Validation errors: {errors}")

    def test_required_roles_and_handlers_exist(self) -> None:
        for role in ("common_hardening", "nginx_edge", "ops_toolkit"):
            self.assertTrue((ROOT / "roles" / role / "tasks" / "main.yml").is_file())
            self.assertTrue((ROOT / "roles" / role / "handlers" / "main.yml").is_file())

    def test_rolling_update_safety_controls(self) -> None:
        text = (ROOT / "playbooks" / "rolling_app_update.yml").read_text(encoding="utf-8")
        self.assertIn("serial: 1", text)
        self.assertIn("max_fail_percentage: 0", text)


if __name__ == "__main__":
    unittest.main(verbosity=2)
