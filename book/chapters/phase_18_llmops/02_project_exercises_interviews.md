# Phase 18 (Part 2) — Project 18, Exercises & Interview Prep

## 18.5 Industry Project 18: Scalable Multi-Model LLM Gateway (`projects/phase-18-llmops-gateway/`)

```text
projects/phase-18-llmops-gateway/
├── k8s/vllm-deployment.yaml   # vLLM v0.35.0 GPU Deployment (/dev/shm 8Gi, GPU taint)
├── src/llm_gateway.py         # VRAM estimator, TPM token bucket, tiered router & /metrics
└── tests/test_llmops.py       # 3 unit tests (VRAM math, TPM 429/refill, routing/cost/manifest)
```

### Kubernetes `vLLM v0.35.0` GPU Manifest (`k8s/vllm-deployment.yaml`)

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: vllm-inference
  namespace: nexus-ai
spec:
  replicas: 1
  selector: { matchLabels: { app: vllm-inference } }
  template:
    metadata: { labels: { app: vllm-inference } }
    spec:
      tolerations:
        - { key: nvidia.com/gpu, operator: Exists, effect: NoSchedule }
      containers:
        - name: vllm
          image: vllm/vllm-openai:v0.35.0
          args: ["--model=meta-llama/Llama-3.1-8B-Instruct", "--max-model-len=8192", "--gpu-memory-utilization=0.90"]
          ports: [{ containerPort: 8000, name: http }]
          resources:
            limits: { nvidia.com/gpu: "1", memory: 32Gi }
          volumeMounts: [{ name: dshm, mountPath: /dev/shm }]
          readinessProbe:
            httpGet: { path: /health, port: http }
            initialDelaySeconds: 60
            periodSeconds: 10
      volumes:
        - name: dshm
          emptyDir: { medium: Memory, sizeLimit: 8Gi }
```

### Run & Verify Locally

```bash
python -m unittest discover -s projects/phase-18-llmops-gateway/tests -v
```

- **Verified offline:** `test_llmops.py` confirms VRAM sizing (`BF16`/`FP8`/`INT4`), **TPM token-bucket `429` rejection + refill recovery**, tiered routing cost calculation, Prometheus `/metrics` output, and valid `vLLM v0.35.0` GPU manifest fields (`/dev/shm`, toleration, `nvidia.com/gpu`).

## 18.6 Exercises (Section H)
- **Beginner:** (1) Run `estimate_vram_gb(70, "bf16")` vs `"fp8"` vs `"int4"` in Python; (2) explain `TTFT` vs `TPOT` to a backend engineer.
- **Intermediate:** (3) Add a per-tenant **daily USD hard cap** returning `402`/`429` inside `LLMGateway.handle_request()`; (4) verify Nginx `proxy_buffering off` preserves token streaming.
- **Advanced:** (5) Deploy `Ollama v0.40.25` locally for dev parity, then stand up **LiteLLM `v1.108.35 LTS`** fronting both local and hosted fallback routes with Prometheus alerts on `429` spikes.

## 18.7 Interview Preparation (Section I)
1. **TTFT vs. TPOT?** TTFT (*Time To First Token*) measures prompt **prefill** latency (**compute-bound**); TPOT (*Time Per Output Token*) measures autoregressive **decode** speed (**memory-bandwidth-bound**).
2. **How does PagedAttention (`vLLM`) improve GPU throughput?** Virtualizes KV-cache allocations into non-contiguous fixed-size blocks (like OS RAM pages), eliminating pre-allocation waste and allowing larger continuous batches.
3. **Why rate-limit by TPM instead of RPM?** Prompt/completion sizes vary `100×`–`1000×`; RPM lets one massive prompt starve GPU compute and blow token budgets.
4. **Why mount `8Gi` memory `emptyDir` at `/dev/shm`?** Default container `/dev/shm` is `64 MB`, crashing multi-GPU NCCL shared-memory IPC during tensor-parallel startup.
5. **When should a team run self-hosted `vLLM` vs. hosted LLM APIs?** Use hosted APIs for spiky/low volume and frontier reasoning; self-host `vLLM` (`FP8`) when steady high volume, data residency, or predictable latency justifies 24×7 GPU spend.
