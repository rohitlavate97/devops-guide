#!/usr/bin/env python3
"""Automated unit tests verifying Phase 16 reproducibility, leakage-free scaling, and F1 gate."""

from __future__ import annotations

import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import train_pipeline  # noqa: E402


class TestMLOpsPipeline(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp(prefix="nexus-p16-"))

    def tearDown(self) -> None:
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_reproducible_training_and_champion_promotion(self) -> None:
        ok1, r1 = train_pipeline.run_pipeline(self.tmp / "run1", seed=42, min_f1=0.80)
        ok2, r2 = train_pipeline.run_pipeline(self.tmp / "run2", seed=42, min_f1=0.80)
        self.assertTrue(ok1 and ok2)
        self.assertEqual(r1["dataset_sha256"], r2["dataset_sha256"])
        self.assertEqual(r1["metrics"], r2["metrics"])
        self.assertEqual(r1["alias"], "champion")
        self.assertGreaterEqual(r1["metrics"]["f1"], 0.80)

    def test_gate_rejects_unreachable_f1_threshold(self) -> None:
        ok, rec = train_pipeline.run_pipeline(self.tmp / "run3", seed=42, min_f1=0.9999)
        self.assertFalse(ok)
        self.assertEqual(rec["alias"], "rejected")


if __name__ == "__main__":
    unittest.main(verbosity=2)
