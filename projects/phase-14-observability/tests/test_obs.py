#!/usr/bin/env python3
"""Unit tests for Phase 14 Observability stack validator."""

from __future__ import annotations

import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import validate_obs as val  # noqa: E402


class TestObservabilityProject(unittest.TestCase):
    def test_observability_stack_passes_checks(self) -> None:
        self.assertEqual(val.validate(ROOT), [])

    def test_missing_memory_limiter_and_burn_rate_fail(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            troot = Path(tmp)
            shutil.copytree(ROOT / "prometheus", troot / "prometheus")
            shutil.copytree(ROOT / "otel", troot / "otel")
            shutil.copy2(ROOT / "docker-compose.yml", troot / "docker-compose.yml")
            otel = troot / "otel" / "otel-collector-config.yaml"
            otel.write_text(otel.read_text(encoding="utf-8").replace("memory_limiter:", "removed_limiter:"), encoding="utf-8")
            alerts = troot / "prometheus" / "alerts.yml"
            alerts.write_text(alerts.read_text(encoding="utf-8").replace("HighErrorBurnRateFast", "RemovedAlert"), encoding="utf-8")
            errs = val.validate(troot)
            self.assertEqual(len(errs), 2)


if __name__ == "__main__":
    unittest.main(verbosity=2)
