#!/usr/bin/env python3
"""Offline validation + real javac compilation smoke test for Phase 06 project."""

from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import validate_maven_project  # noqa: E402


class TestBuildProject(unittest.TestCase):
    def test_maven_xml_and_policy_gates(self) -> None:
        errors = validate_maven_project.validate(ROOT)
        self.assertEqual(errors, [], f"Validation errors: {errors}")

    def test_main_java_modules_compile_with_local_jdk(self) -> None:
        javac = shutil.which("javac")
        if not javac:
            self.skipTest("javac not available locally")
        sources = [
            str(ROOT / "nexus-common/src/main/java/com/nexusflow/common/Money.java"),
            str(ROOT / "order-service/src/main/java/com/nexusflow/order/OrderCalculator.java"),
            str(ROOT / "catalog-service/src/main/java/com/nexusflow/catalog/CatalogPricing.java"),
        ]
        with tempfile.TemporaryDirectory() as out_dir:
            res = subprocess.run(
                [javac, "--release", "21", "-d", out_dir, *sources],
                capture_output=True, text=True, check=False,
            )
            self.assertEqual(res.returncode, 0, f"javac failed:\n{res.stderr}")


if __name__ == "__main__":
    unittest.main(verbosity=2)
