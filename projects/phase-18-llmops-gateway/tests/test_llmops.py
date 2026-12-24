#!/usr/bin/env python3
"""Unit tests verifying VRAM math, tiered routing, TPM rate limiting, cost tracking, and vLLM manifest."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import llm_gateway  # noqa: E402


class TestLLMOpsGateway(unittest.TestCase):
    def test_vram_quantization_scaling(self) -> None:
        bf16 = llm_gateway.estimate_vram_gb(70.0, "bf16", context_tokens=8192)
        fp8 = llm_gateway.estimate_vram_gb(70.0, "fp8", context_tokens=8192)
        int4 = llm_gateway.estimate_vram_gb(70.0, "int4", context_tokens=8192)
        self.assertGreater(bf16, fp8)
        self.assertGreater(fp8, int4)
        self.assertLess(int4, 60.0)  # Fits comfortably on a single 80GB GPU!

    def test_routing_tpm_limit_cost_and_metrics(self) -> None:
        gw = llm_gateway.LLMGateway(tpm_per_tenant=5000)
        r1 = gw.handle_request("acme", 1000, 500, complexity="low", now=100.0)
        self.assertEqual(r1["status"], 200)
        self.assertEqual(r1["model"], "local-vllm-small")

        r2 = gw.handle_request("acme", 2000, 1000, complexity="high", now=100.0)
        self.assertEqual(r2["status"], 200)
        self.assertEqual(r2["model"], "hosted-frontier")
        self.assertGreater(r2["cost_usd"], r1["cost_usd"])

        # Remaining bucket = 500 tokens -> requesting 1000 MUST return 429!
        r3 = gw.handle_request("acme", 800, 200, complexity="low", now=100.0)
        self.assertEqual(r3["status"], 429)

        # After 60s full refill -> allowed again!
        r4 = gw.handle_request("acme", 800, 200, complexity="low", now=160.0)
        self.assertEqual(r4["status"], 200)

        prom = gw.render_metrics()
        self.assertIn("nexus_llm_rate_limited_total 1", prom)
        self.assertIn('nexus_llm_tokens_total{model="local-vllm-small"}', prom)

    def test_vllm_manifest_has_dshm_and_version(self) -> None:
        yml = (ROOT / "k8s/vllm-deployment.yaml").read_text(encoding="utf-8")
        self.assertIn("vllm/vllm-openai:v0.35.0", yml)
        self.assertIn("mountPath: /dev/shm", yml)
        self.assertIn("nvidia.com/gpu", yml)


if __name__ == "__main__":
    unittest.main(verbosity=2)
