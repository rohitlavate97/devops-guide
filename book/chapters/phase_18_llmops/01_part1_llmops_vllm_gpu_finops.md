# Phase 18 — LLMOps and Generative AI Infrastructure

> **Verified Phase 18 Baseline (December 2026):**  
> **Serving Engines:** **`vLLM v0.35.0`** (PagedAttention + continuous batching) | **Ollama `v0.40.25`** (local dev) | **Hugging Face**  
> **AI Gateway:** **LiteLLM `v1.108.35 LTS` / `v1.114.2`** *(patched Dec 2026 security fixes — never deploy unpatched older minors!)*  
> **Companion Project:** `projects/phase-18-llmops-gateway/`

---

## 18.1 LLM Inference Internals: Prefill, Decode, KV Cache & PagedAttention

Large Language Model serving behaves completely differently from classic ML or REST APIs because autoregressive generation runs in **two distinct hardware-bound phases**:

1. **Prefill Phase (`TTFT` — Time To First Token):** Processes the entire prompt in parallel → **GPU compute-bound (FLOPs)**. Giant RAG contexts inflate TTFT directly!
2. **Decode Phase (`TPOT` — Time Per Output Token):** Generates tokens one-by-one reading *every* weight + KV cache from HBM every step → **GPU memory-bandwidth-bound**!

- **KV Cache:** Caches attention Key/Value tensors for prompt & prior generated tokens so decode avoids recomputing `O(n²)` attention—but grows linearly with `batch × context_len × layers`!
- **PagedAttention (`vLLM v0.35.0`):** Borrows OS virtual-memory paging to allocate non-contiguous KV-cache blocks on demand—cutting VRAM fragmentation waste from `~60–80%` down to `< 4%` and unlocking **continuous (iteration-level) batching** (new requests join mid-generation instead of waiting for the slowest request in a static batch!).

```mermaid
flowchart TB
    APP["Web / FastAPI / Agent Clients"] --> GW["LiteLLM v1.108.35 LTS Gateway (Auth, TPM Limit, Routing, Fallback, Cost)"]
    GW -- "Simple / Low-Cost" --> VL["vLLM v0.35.0 (Self-Hosted GPU Pool, FP8, PagedAttention)"]
    GW -- "Medium" --> MID["Hosted Balanced Model API"]
    GW -- "Complex / >32k ctx" --> FR["Hosted Frontier Model API"]
    GW --> PROM["Prometheus /metrics (TPM, TTFT, TPOT, USD/Tenant, 429s)"]
    VL --> DCGM["NVIDIA DCGM Exporter (GPU Util %, VRAM, Temp)"]
```

## 18.2 GPU VRAM Sizing, Quantization & Hosted vs. Self-Hosted

**Back-of-the-Envelope VRAM Formula:**

$$\text{VRAM (GiB)} \approx \left(\text{Params (B)} \times \text{Bytes/Param} + \text{KV Cache (GiB)}\right) \times 1.20$$

| Precision / Quant | Bytes / Param | Weights Only (`8B`) | Weights Only (`70B`) | Quality / Speed Trade-Off |
| :--- | :---: | :---: | :---: | :--- |
| **`BF16` / `FP16`** | `2.0 B` | `~16 GB` | `~140 GB` | Reference baseline precision |
| **`FP8`** | `1.0 B` | `~8 GB` | `~70 GB` | **Sweet spot** on H100/H200/L40S — ~2× throughput, minimal loss |
| **`INT4` (AWQ/GPTQ)** | `0.5 B` | `~4 GB` | `~35 GB` | Fits single consumer/enterprise GPU; test eval accuracy carefully |

### Hosted API vs. Self-Hosted `vLLM` vs. Local Ollama

| Criteria | **Hosted LLM API** | **Self-Hosted `vLLM v0.35.0`** | **Ollama `v0.40.25`** |
| :--- | :--- | :--- | :--- |
| **Data Residency** | Third-party cloud (check ZDR/BAA!) | **Full VPC isolation** | Local laptop / air-gap dev box |
| **Idle Cost** | **`$0` at low traffic** | **High** (reserved GPUs bill 24×7!) | Local hardware |
| **Break-Even Fit** | Spiky traffic, frontier reasoning | High steady RPS, privacy, predictable latency | Developer prototyping & CI smoke tests |

## 18.3 API Gateway Controls: TPM Rate Limits, Routing & FinOps

- **Why Requests/Min (RPM) Fails for LLMs:** A single `100,000`-token RAG request costs `200×` more GPU compute and dollars than a `500`-token chat ping! Enforce **Tokens Per Minute (TPM)** + **per-tenant daily USD budgets** inside **LiteLLM**!
- **Tiered Model Routing:** Send classification/extraction/FAQ traffic to `local-vllm-small` (`$0.0001/$0.0002` per 1k illustrative), medium tasks to `hosted-balanced`, and reserve `hosted-frontier` strictly for complex reasoning or `>32k` contexts — routinely cutting LLM spend **50–70%**!
- **Security Note:** Always pin **LiteLLM `v1.108.35 LTS` or `v1.114.2+`** (patched December 2026 auth/security advisories) and keep `/dev/shm` sized (`8Gi`) on GPU pods for NCCL tensor-parallel IPC!

## 18.4 LLMOps Troubleshooting Playbook

| Symptom | Root Cause | Diagnostic Check | Fix |
| :--- | :--- | :--- | :--- |
| **vLLM OOM / crash on startup** | Weights + KV cache > VRAM, or default `gpu-memory-utilization` | `nvidia-smi` + vLLM startup logs | Lower `--max-model-len`, switch to **FP8/INT4**, or add tensor parallelism |
| **High `TTFT` spike** | Long RAG prompts or waiting queue saturated | `vllm:time_to_first_token_seconds` & queue gauge | Cap prompt size, enable prefix caching, scale GPU replicas |
| **NCCL crash on multi-GPU pod** | Default Docker/K8s **`/dev/shm` is `64 MB`!** | NCCL shared-memory error in logs | Mount `emptyDir: { medium: Memory, sizeLimit: 8Gi }` at `/dev/shm` |
| **Surprise `$10k` token bill** | Uncapped agent loop hitting frontier model | `nexus_llm_cost_usd_total{tenant=...}` | Enforce TPM token bucket + daily USD hard stop + tiered routing |
| **Proxy buffers SSE output** | Nginx/ALB buffering delays streaming tokens | `curl -N` checks chunk arrival | Set `proxy_buffering off;` (Phase 02!) + `text/event-stream` |
