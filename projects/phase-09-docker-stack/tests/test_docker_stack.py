#!/usr/bin/env python3
"""Unit tests for Phase 09 Docker stack."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import validate_docker_stack  # noqa: E402


class TestDockerStack(unittest.TestCase):
    def test_stack_passes_security_and_2026_spec_checks(self) -> None:
        errors = validate_docker_stack.validate(ROOT)
        self.assertEqual(errors, [], f"Errors: {errors}")


if __name__ == "__main__":
    unittest.main(verbosity=2)
