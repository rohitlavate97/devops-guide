#!/usr/bin/env python3
"""Unit tests for Phase 12 Kubernetes / EKS Helm chart validator."""

from __future__ import annotations

import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import validate_k8s_chart as val  # noqa: E402


class TestK8sChart(unittest.TestCase):
    def test_chart_passes_pss_and_gateway_api_checks(self) -> None:
        self.assertEqual(val.validate(ROOT), [])

    def test_legacy_ingress_nginx_and_root_fail(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            troot = Path(tmp)
            shutil.copytree(ROOT / "charts", troot / "charts")
            vals = troot / "charts" / "order-service" / "values.yaml"
            vals.write_text(vals.read_text(encoding="utf-8").replace("runAsNonRoot: true", "runAsNonRoot: false"), encoding="utf-8")
            hr = troot / "charts" / "order-service" / "templates" / "httproute.yaml"
            hr.write_text(hr.read_text(encoding="utf-8") + "\n# kubernetes.io/ingress.class: nginx\n", encoding="utf-8")
            errs = val.validate(troot)
            self.assertGreaterEqual(len(errs), 2)


if __name__ == "__main__":
    unittest.main(verbosity=2)
