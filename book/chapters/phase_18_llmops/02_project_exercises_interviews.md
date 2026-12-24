# Phase 18 (Part 2) — Project 18, Exercises & Interview Prep

## 18.4 Project 18: Scalable LLM Gateway & Cost Tracker (`projects/phase-18-llmops-gateway/`)
- `src/llm_gateway.py`: implements **VRAM/KV-cache estimator**, **token-bucket TPM rate limiter** per tenant (`429` on burst exhaustion!), **tiered model router** (`simple` → local quantized vLLM, `complex` → hosted frontier model with automatic cost calc), and **Prometheus `/metrics`** exposition (`nexus_llm_tokens_total`, `nexus_llm_cost_usd_total`, `nexus_llm_rate_limited_total`).
- `k8s/vllm-deployment.yaml`: GPU-tainted K8s Deployment pinning **`vllm/vllm-openai:v0.35.0`**, `/dev/shm` sizing (`emptyDir: medium: Memory`), `nvidia.com/gpu: 1`, and readiness probe!

## 18.5 Exercises & Interview Prep (Sections H & I)
- **Exercises:** (1) Run `python -m unittest discover -s projects/phase-18-llmops-gateway/tests -v`; (2) estimate VRAM for a 70B model in `BF16` vs `FP8` vs `INT4` at 32k context; (3) test TPM rate-limit exhaustion returning `rate_limited=True`; (4) explain why `/dev/shm` must be enlarged in GPU containers; (5) review LiteLLM Dec 2026 virtual-key security advisory.
- **Interview Q&A:**
  1. **TTFT vs. TPOT?** TTFT = prefill latency until first streamed token (compute-bound); TPOT = decode time per subsequent token (memory-bandwidth-bound).
  2. **How does PagedAttention (vLLM) boost throughput?** Allocates KV cache in virtualized fixed-size pages like OS virtual memory, eliminating contiguous pre-allocation waste and enabling higher concurrent batch sizes!
  3. **Why rate-limit LLMs by TPM instead of RPS?** Prompt lengths vary by 1,000×; RPS lets a single tenant saturate every GPU with huge-context requests.
  4. **How do you cut LLM inference cost by 50–80%?** Tiered routing (small vs frontier), prompt prefix caching, quantization (`FP8`/`INT4`), `max_tokens` caps, self-hosting vLLM at steady high utilization, and batch APIs for offline workloads!
  5. **What Kubernetes gotcha crashes PyTorch/vLLM pods despite free RAM?** Default `64 MB` **`/dev/shm`** shared memory! Mount an `emptyDir` with `medium: Memory`.
