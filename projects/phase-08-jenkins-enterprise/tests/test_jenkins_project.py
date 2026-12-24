#!/usr/bin/env python3
"""Unit tests for Phase 08 Jenkins enterprise project."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import validate_jenkins_repo  # noqa: E402


class TestJenkinsEnterprise(unittest.TestCase):
    def test_repo_passes_policy_validator(self) -> None:
        errors = validate_jenkins_repo.validate(ROOT)
        self.assertEqual(errors, [], f"Errors: {errors}")

    def test_compose_uses_verified_lts_jdk21_and_loopback(self) -> None:
        dc = (ROOT / "docker-compose.yml").read_text(encoding="utf-8")
        self.assertIn("2.580.3-lts-jdk21", dc)
        self.assertIn("127.0.0.1:8088:8080", dc)


if __name__ == "__main__":
    unittest.main(verbosity=2)
