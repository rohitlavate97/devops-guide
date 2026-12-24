# Phase 18 — LLMOps and Generative AI Infrastructure

> **Verified Phase 18 Baseline (December 2026):**  
> **vLLM:** **`v0.35.0`** (Python 3.14, CUDA 13.2.1, ROCm 10.1) | **Ollama:** **`v0.40.25`** (local dev) | **LiteLLM:** **`v1.108.35 LTS`** / **`v1.114.2`** *(must stay patched `>= 1.108.33` / `1.114.1` for Dec 2026 gateway auth fixes!)*  
> **Companion Project:** `projects/phase-18-llmops-gateway/`

---

## 18.1 Hosted vs. Self-Hosted & Serving Engines (Topics 1–7)

- **Hosted APIs** (Bedrock, Vertex, OpenAI, Anthropic): zero GPU ops, elastic scale, frontier reasoning models—watch **data residency, rate limits, and per-token spend at high QPS**.
- **Self-Hosted Open-Weight Models** (Hugging Face `safetensors` served via **vLLM `v0.35.0`**, **Ollama `v0.40.25`** for dev, or **KServe `v0.17` `LLMInferenceService`**): predictable fixed GPU cost at sustained load, full VPC data privacy, fine-tuned/quantized control!

```mermaid
flowchart LR
    APP["Apps / Agents"] --> GW["AI API Gateway (LiteLLM v1.108 LTS / Envoy AI GW: Auth, TPM Rate Limit, Routing, Cost)"]
    GW -- "Simple / Cheap Tier" --> V1["vLLM v0.35.0 (INT4/FP8 Small Model, GPU Pool)"]
    GW -- "Hard / Fallback Tier" --> API["Hosted Frontier Model (Bedrock / OpenAI / Anthropic)"]
    GW --> MET["Prometheus v3.17 (TTFT, TPOT, Tokens/s, $/tenant)"]
```

## 18.2 GPU VRAM Math, Quantization, Continuous Batching & KV Cache (Topics 8–16)

- **Two Inference Phases:**
  1. **Prefill** (compute-bound): processes prompt tokens in parallel → determines **TTFT** (*Time To First Token*).
  2. **Decode** (memory-bandwidth-bound): generates 1 token at a time using **KV cache** → determines **TPOT / ITL** (*Time Per Output Token*).
- **VRAM Sizing Rule of Thumb:** `Total VRAM ≈ Weight Bytes + KV Cache + CUDA/Activation Overhead (~15–20%)`.
  - **FP16/BF16:** `2 bytes/param` (70B model ≈ **140 GB** weights alone!)
  - **FP8:** `1 byte/param` (70B ≈ **70 GB**)
  - **INT4 (AWQ/GPTQ):** `0.5 bytes/param` (70B ≈ **35 GB** — fits 1× 80 GB GPU with generous KV cache!)
- **PagedAttention & Continuous Batching (vLLM):** Stores KV cache in non-contiguous paged memory blocks (zero fragmentation waste!) and dynamically inserts/evicts requests at **every decode iteration** rather than waiting for the longest sequence in a static batch!

## 18.3 Routing, Rate Limiting, Monitoring & Cost Optimization (Topics 17–22)

1. **Rate limit by TOKENS per minute (TPM)**, not just requests/sec — one 100k-token RAG prompt consumes 100× the GPU compute of a short chat message!
2. **Tiered Model Routing:** route classification/extraction to small fast models (or local vLLM) and reserve frontier models for complex synthesis.
3. **Prompt Prefix Caching:** keep static system prompts first so repeated prefixes reuse KV cache (cutting TTFT & input cost dramatically!).
4. **Always pin gateway patches** (e.g., LiteLLM Dec 2026 auth-bypass patches!) and stream with `proxy_buffering off;` (Phase 02!).
