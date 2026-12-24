#!/usr/bin/env python3
"""Unit tests for Phase 11 AWS HA full-stack offline validator."""

from __future__ import annotations

import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import validate_aws_project as val  # noqa: E402


class TestAwsHaProject(unittest.TestCase):
    def test_repo_passes_offline_static_checks(self) -> None:
        self.assertEqual(val.validate(ROOT), [])

    def test_missing_source_account_or_wildcard_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            troot = Path(tmp)
            shutil.copytree(ROOT / "iam", troot / "iam")
            shutil.copytree(ROOT / "terraform", troot / "terraform")
            trust = troot / "iam" / "ecs-task-execution-trust.json"
            trust.write_text(trust.read_text(encoding="utf-8").replace("aws:SourceAccount", "aws:Removed"), encoding="utf-8")
            pol = troot / "iam" / "app-secrets-policy.json"
            pol.write_text('{"Version":"2012-10-17","Statement":[{"Sid":"Bad","Effect":"Allow","Action":"*","Resource":"*"}]}', encoding="utf-8")
            errs = val.validate(troot)
            self.assertGreaterEqual(len(errs), 2)


if __name__ == "__main__":
    unittest.main(verbosity=2)
