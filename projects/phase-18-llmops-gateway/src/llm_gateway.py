#!/usr/bin/env python3
"""Zero-dependency LLMOps gateway core: VRAM estimator, TPM rate limiter, router & cost tracker."""

from __future__ import annotations

import math
import time
from dataclasses import dataclass

BYTES_PER_PARAM = {"bf16": 2.0, "fp16": 2.0, "fp8": 1.0, "int4": 0.5}

MODEL_PRICING_PER_1K = {
    "local-vllm-small": {"in": 0.0001, "out": 0.0002},
    "hosted-balanced":  {"in": 0.0010, "out": 0.0040},
    "hosted-frontier":  {"in": 0.0050, "out": 0.0150},
}


def estimate_vram_gb(params_billions: float, quant: str, *, context_tokens: int = 8192, kv_bytes_per_token_kb: float = 128.0, overhead_ratio: float = 0.20) -> float:
    """Estimate GPU VRAM in GiB = model weights + KV cache + runtime/activation headroom."""
    bpp = BYTES_PER_PARAM[quant.lower()]
    weights_gb = params_billions * bpp
    kv_gb = (context_tokens * kv_bytes_per_token_kb) / (1024.0 * 1024.0)
    return round((weights_gb + kv_gb) * (1.0 + overhead_ratio), 2)


def route_model(prompt_tokens: int, complexity: str) -> str:
    """Tiered model routing to balance quality, TTFT, and token cost."""
    if complexity == "high" or prompt_tokens > 32000:
        return "hosted-frontier"
    if complexity == "medium" or prompt_tokens > 4000:
        return "hosted-balanced"
    return "local-vllm-small"


def compute_cost_usd(model: str, input_tokens: int, output_tokens: int) -> float:
    p = MODEL_PRICING_PER_1K[model]
    return round((input_tokens / 1000.0) * p["in"] + (output_tokens / 1000.0) * p["out"], 6)


@dataclass
class TokenBucket:
    capacity: float
    refill_per_sec: float
    tokens: float
    last_refill: float


class TenantTPMLimiter:
    """Tokens-Per-Minute (TPM) rate limiter protecting GPU queues & spend budgets."""

    def __init__(self, tpm_limit: int) -> None:
        self.tpm_limit = float(tpm_limit)
        self._buckets: dict[str, TokenBucket] = {}

    def allow(self, tenant: str, tokens_requested: int, *, now: float | None = None) -> bool:
        ts = now if now is not None else time.monotonic()
        b = self._buckets.get(tenant)
        if b is None:
            b = TokenBucket(self.tpm_limit, self.tpm_limit / 60.0, self.tpm_limit, ts)
            self._buckets[tenant] = b
        elapsed = max(0.0, ts - b.last_refill)
        b.tokens = min(b.capacity, b.tokens + elapsed * b.refill_per_sec)
        b.last_refill = ts
        if tokens_requested > b.tokens:
            return False
        b.tokens -= tokens_requested
        return True


class LLMGateway:
    def __init__(self, tpm_per_tenant: int = 10000) -> None:
        self.limiter = TenantTPMLimiter(tpm_per_tenant)
        self.tokens_total: dict[str, int] = {}
        self.cost_usd_total: dict[str, float] = {}
        self.rate_limited_total = 0

    def handle_request(self, tenant: str, input_tokens: int, output_tokens: int, complexity: str = "low", *, now: float | None = None) -> dict:
        needed = input_tokens + output_tokens
        if not self.limiter.allow(tenant, needed, now=now):
            self.rate_limited_total += 1
            return {"status": 429, "error": "tpm_rate_limit_exceeded", "tenant": tenant}
        model = route_model(input_tokens, complexity)
        cost = compute_cost_usd(model, input_tokens, output_tokens)
        self.tokens_total[model] = self.tokens_total.get(model, 0) + needed
        self.cost_usd_total[tenant] = round(self.cost_usd_total.get(tenant, 0.0) + cost, 6)
        return {"status": 200, "model": model, "tokens": needed, "cost_usd": cost}

    def render_metrics(self) -> str:
        lines = [
            "# HELP nexus_llm_rate_limited_total Requests rejected by TPM limiter.",
            "# TYPE nexus_llm_rate_limited_total counter",
            f"nexus_llm_rate_limited_total {self.rate_limited_total}",
        ]
        for model, count in sorted(self.tokens_total.items()):
            lines.append(f'nexus_llm_tokens_total{{model="{model}"}} {count}')
        for tenant, usd in sorted(self.cost_usd_total.items()):
            lines.append(f'nexus_llm_cost_usd_total{{tenant="{tenant}"}} {usd}')
        return "\n".join(lines) + "\n"
