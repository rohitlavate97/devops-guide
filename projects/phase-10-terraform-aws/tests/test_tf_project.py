#!/usr/bin/env python3
"""Unit tests for Phase 10 Terraform project."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import validate_tf_repo  # noqa: E402


class TestTerraformAWS(unittest.TestCase):
    def test_repo_passes_modern_tf_and_security_checks(self) -> None:
        errors = validate_tf_repo.validate(ROOT)
        self.assertEqual(errors, [], f"Errors: {errors}")


if __name__ == "__main__":
    unittest.main(verbosity=2)
