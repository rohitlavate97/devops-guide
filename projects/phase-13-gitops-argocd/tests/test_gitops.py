#!/usr/bin/env python3
"""Unit tests for Phase 13 GitOps / Argo CD / Rollouts validator."""

from __future__ import annotations

import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import validate_gitops as val  # noqa: E402


class TestGitOpsProject(unittest.TestCase):
    def test_gitops_repo_passes_checks(self) -> None:
        self.assertEqual(val.validate(ROOT), [])

    def test_unrestricted_project_and_missing_overlay_fail(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            troot = Path(tmp)
            shutil.copytree(ROOT / "argocd", troot / "argocd")
            shutil.copytree(ROOT / "kustomize", troot / "kustomize")
            shutil.copytree(ROOT / "rollouts", troot / "rollouts")
            proj = troot / "argocd" / "appproject-nexusflow.yaml"
            proj.write_text(proj.read_text(encoding="utf-8").replace("clusterResourceWhitelist: []", "clusterResourceWhitelist: ['*']"), encoding="utf-8")
            (troot / "kustomize" / "overlays" / "prod" / "kustomization.yaml").unlink()
            errs = val.validate(troot)
            self.assertEqual(len(errs), 2)


if __name__ == "__main__":
    unittest.main(verbosity=2)
