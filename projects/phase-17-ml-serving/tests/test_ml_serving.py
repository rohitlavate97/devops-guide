#!/usr/bin/env python3
"""End-to-end test connecting Phase 16 training artifact -> Phase 17 HTTP inference, /metrics & PSI drift."""

from __future__ import annotations

import json
import random
import shutil
import sys
import tempfile
import threading
import unittest
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
P16_SRC = ROOT.parent / "phase-16-mlops-training" / "src"
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(P16_SRC))

import serving  # noqa: E402
import train_pipeline  # noqa: E402


class TestMLServingAndDrift(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp(prefix="nexus-p17-"))
        ok, _ = train_pipeline.run_pipeline(self.tmp, seed=42, min_f1=0.80)
        assert ok
        self.srv = serving.start_server(self.tmp / "model_registry.json", port=0)
        self.port = self.srv.server_address[1]
        self.thread = threading.Thread(target=self.srv.serve_forever, daemon=True)
        self.thread.start()

    def tearDown(self) -> None:
        self.srv.shutdown()
        self.srv.server_close()
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_predict_and_prometheus_metrics_live(self) -> None:
        req = urllib.request.Request(
            f"http://127.0.0.1:{self.port}/predict",
            data=json.dumps({"tenure": 2.0, "tickets": 10.0, "usage": 0.15}).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=3) as resp:
            out = json.loads(resp.read().decode("utf-8"))
        self.assertTrue(out["churn_predicted"])
        self.assertEqual(out["alias"], "champion")

        with urllib.request.urlopen(f"http://127.0.0.1:{self.port}/metrics", timeout=3) as resp:
            metrics_txt = resp.read().decode("utf-8")
        self.assertIn("nexus_ml_predictions_total", metrics_txt)
        self.assertIn('alias="champion"} 1', metrics_txt)

    def test_psi_drift_triggers_retraining_on_shifted_distribution(self) -> None:
        rng = random.Random(7)
        baseline = [rng.gauss(3.0, 1.0) for _ in range(500)]
        same = [rng.gauss(3.0, 1.0) for _ in range(500)]
        shifted = [rng.gauss(8.0, 1.2) for _ in range(500)]

        psi_ok = serving.compute_psi(baseline, same)
        st_ok, retrain_ok = serving.drift_status(psi_ok)
        self.assertEqual(st_ok, "STABLE")
        self.assertFalse(retrain_ok)

        psi_bad = serving.compute_psi(baseline, shifted)
        st_bad, retrain_bad = serving.drift_status(psi_bad)
        self.assertEqual(st_bad, "DRIFT_CRITICAL")
        self.assertTrue(retrain_bad)


if __name__ == "__main__":
    unittest.main(verbosity=2)
