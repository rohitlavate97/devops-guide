#!/usr/bin/env python3
"""Automated unit & integration tests for Phase 03 GitHub Team Workflow project.

Spins up disposable temp Git repositories to test real Git hook execution
(pre-commit secret blocking, commit-msg Conventional Commits, pre-push main guard),
SemVer calculation, Repository Rulesets JSON, and PR workflow hygiene.
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import semver_bump  # noqa: E402


def find_bash() -> str:
    for candidate in (r"C:\Program Files\Git\bin\bash.exe", "/bin/bash", shutil.which("bash")):
        if candidate and Path(candidate).exists():
            return candidate
    raise RuntimeError("bash executable not found")


BASH = find_bash()


class TestSemVerAndGovernance(unittest.TestCase):
    def test_semver_minor_patch_major_and_none(self) -> None:
        v, bump, _ = semver_bump.compute_next_version("1.2.3", ["chore: bump docs"])
        self.assertEqual((v, bump), ("1.2.3", "none"))

        v, bump, _ = semver_bump.compute_next_version("1.2.3", ["fix(nginx): trim header"])
        self.assertEqual((v, bump), ("1.2.4", "patch"))

        v, bump, _ = semver_bump.compute_next_version("1.2.3", ["fix: a", "feat(orders): idempotency"])
        self.assertEqual((v, bump), ("1.3.0", "minor"))

        v, bump, _ = semver_bump.compute_next_version("1.2.3", ["feat(api)!: rename status"])
        self.assertEqual((v, bump), ("2.0.0", "major"))

        v, bump, _ = semver_bump.compute_next_version(
            "1.2.3", ["feat: new\n\nBREAKING CHANGE: drops v1 endpoint"]
        )
        self.assertEqual((v, bump), ("2.0.0", "major"))

    def test_rulesets_json_valid_and_strict(self) -> None:
        main_rs = json.loads((ROOT / ".github/rulesets/main-branch-ruleset.json").read_text(encoding="utf-8"))
        self.assertEqual(main_rs["target"], "branch")
        self.assertEqual(main_rs["enforcement"], "active")
        rule_types = {r["type"] for r in main_rs["rules"]}
        for required in ("deletion", "non_fast_forward", "required_linear_history", "required_signatures", "pull_request", "required_status_checks"):
            self.assertIn(required, rule_types)

        tag_rs = json.loads((ROOT / ".github/rulesets/release-tags-ruleset.json").read_text(encoding="utf-8"))
        self.assertEqual(tag_rs["target"], "tag")
        self.assertIn("refs/tags/v*", tag_rs["conditions"]["ref_name"]["include"])

    def test_pr_workflow_security_baseline(self) -> None:
        wf = (ROOT / ".github/workflows/pr-quality-gate.yml").read_text(encoding="utf-8")
        self.assertIn("actions/checkout@v7", wf)
        self.assertIn("contents: read", wf)
        self.assertIn("cancel-in-progress: true", wf)
        self.assertNotIn("pull_request_target", wf)

    def test_gitattributes_enforces_lf_for_scripts(self) -> None:
        attrs = (ROOT / ".gitattributes").read_text(encoding="utf-8")
        self.assertIn("*.sh text eol=lf", attrs)
        self.assertIn(".githooks/* text eol=lf", attrs)


class TestGitHooksIntegration(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp(prefix="nexus-git-test-"))
        self.env = os.environ.copy()
        self.env.update({
            "GIT_AUTHOR_NAME": "Test Engineer",
            "GIT_AUTHOR_EMAIL": "test@nexusflow.example",
            "GIT_COMMITTER_NAME": "Test Engineer",
            "GIT_COMMITTER_EMAIL": "test@nexusflow.example",
        })
        subprocess.run(["git", "init", "-b", "main"], cwd=self.tmp, env=self.env, check=True, capture_output=True)

    def tearDown(self) -> None:
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_commit_msg_hook(self) -> None:
        hook = str(ROOT / ".githooks/commit-msg")
        msg_file = self.tmp / "COMMIT_EDITMSG"

        msg_file.write_text("bad commit message\n", encoding="utf-8")
        bad = subprocess.run([BASH, hook, str(msg_file)], cwd=self.tmp, capture_output=True, text=True)
        self.assertNotEqual(bad.returncode, 0)

        msg_file.write_text("feat(orders): add idempotency check\n", encoding="utf-8")
        good = subprocess.run([BASH, hook, str(msg_file)], cwd=self.tmp, capture_output=True, text=True)
        self.assertEqual(good.returncode, 0, good.stderr)

    def test_pre_push_blocks_main_allows_feature(self) -> None:
        hook = str(ROOT / ".githooks/pre-push")
        blocked = subprocess.run(
            [BASH, hook, "origin", "https://example.invalid/repo.git"],
            input="refs/heads/main abc123 refs/heads/main def456\n",
            cwd=self.tmp, capture_output=True, text=True,
        )
        self.assertNotEqual(blocked.returncode, 0)

        allowed = subprocess.run(
            [BASH, hook, "origin", "https://example.invalid/repo.git"],
            input="refs/heads/feat/x abc123 refs/heads/feat/x 000000\n",
            cwd=self.tmp, capture_output=True, text=True,
        )
        self.assertEqual(allowed.returncode, 0, allowed.stderr)

    def test_pre_commit_blocks_secret_and_passes_clean_file(self) -> None:
        hook = str(ROOT / ".githooks/pre-commit")
        clean = self.tmp / "hello.py"
        clean.write_text("print('ok')\n", encoding="utf-8")
        subprocess.run(["git", "add", "hello.py"], cwd=self.tmp, env=self.env, check=True)
        res_ok = subprocess.run([BASH, hook], cwd=self.tmp, env=self.env, capture_output=True, text=True)
        self.assertEqual(res_ok.returncode, 0, res_ok.stderr)

        # Build synthetic secret pattern at runtime so static scanners don't flag test source
        fake_key = "AKIA" + "0123456789ABCDEF"
        leak = self.tmp / "leak.txt"
        leak.write_text(f"aws_key={fake_key}\n", encoding="utf-8")
        subprocess.run(["git", "add", "leak.txt"], cwd=self.tmp, env=self.env, check=True)
        res_bad = subprocess.run([BASH, hook], cwd=self.tmp, env=self.env, capture_output=True, text=True)
        self.assertNotEqual(res_bad.returncode, 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
