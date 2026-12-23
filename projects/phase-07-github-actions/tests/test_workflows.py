#!/usr/bin/env python3
"""Automated tests validating all 8 GitHub Actions workflows + negative injection tests."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import validate_workflows  # noqa: E402


class TestGitHubActionsSuite(unittest.TestCase):
    def test_all_eight_workflows_pass_security_lint(self) -> None:
        errors = validate_workflows.validate_all(ROOT)
        self.assertEqual(errors, [], f"Lint errors: {errors}")

    def test_detects_script_injection_vulnerability(self) -> None:
        vuln = (
            "permissions:\n  contents: read\nconcurrency:\n  group: x\n"
            "jobs:\n  j:\n    steps:\n      - run: echo \"${{ github.event.pull_request.title }}\"\n"
        )
        errs = validate_workflows.lint_workflow_text(vuln, "bad.yml")
        self.assertTrue(any("script injection" in e for e in errs))

    def test_detects_static_aws_key_and_deprecated_set_output(self) -> None:
        bad = "run: echo '::set-output name=a::1'\nenv:\n  AWS_SECRET_ACCESS_KEY: secret\n"
        errs = validate_workflows.lint_workflow_text(bad, "bad2.yml")
        self.assertTrue(any("deprecated" in e for e in errs))
        self.assertTrue(any("OIDC" in e for e in errs))


if __name__ == "__main__":
    unittest.main(verbosity=2)
