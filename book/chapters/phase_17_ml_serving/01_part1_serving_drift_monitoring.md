# Phase 17 — ML Model Serving, Inference and Monitoring

> **Verified Phase 17 Baseline (December 2026):**  
> **Serving Platforms:** **FastAPI `0.168.x`** | **KServe `v0.17`** (`LLMInferenceService` + KV-cache-aware routing) | **BentoML** | **NVIDIA Triton** / Ray Serve  
> **Deprecated Notice:** **TorchServe was ARCHIVED on August 7, 2025** — do NOT deploy it on new production workloads!  
> **Monitoring & Drift:** **Evidently AI** | **Prometheus `v3.17.0`** (`PSI`, p95/p99 latency, prediction distribution)  
> **Companion Project:** `projects/phase-17-ml-serving/`

---

## 17.1 Model Serialization & Serving Architecture

Moving a model from a Jupyter notebook to `99.9%` production traffic requires treating serialization format, batching, latency SLA, and drift detection as first-class architecture choices.

| Serialization Format | Security | Cross-Language Portability | Best Fit |
| :--- | :--- | :--- | :--- |
| **JSON Weights / Params** | **Highest** (no arbitrary code exec) | Any language (Java/Go/JS/Python) | Linear/logistic models, lightweight trees |
| **ONNX** | High (graph spec) | C++/Java/Rust/Python/GPU TensorRT | Production CV, tabular XGBoost/LightGBM, low-latency CPU/GPU |
| **Safetensors** | High (zero-copy memory-mapped) | PyTorch/HF/vLLM ecosystem | LLMs & deep-learning checkpoints |
| **`pickle` / `joblib`** | **Unsafe for untrusted files!** (RCE on load) | Python-version brittle | Internal trusted cache *only* — never load user-uploaded pickles! |

```mermaid
flowchart TB
    CLIENT["Spring Boot Order API / Web Clients"] --> GW["Gateway API (TLS 1.3)"]
    GW --> API["FastAPI / KServe v0.17 Inference Service (Champion + Shadow Challenger)"]
    MLF[("MLflow v3.18.2 (@champion) + S3")] --> API
    API --> PROM["Prometheus /metrics (RPS, p99, Predictions, PSI Drift)"]
    API --> LOG["Async Feature/Prediction Log -> Kafka / S3"]
    LOG --> EV["Evidently AI / Batch Drift Evaluator (PSI / KS Test)"]
    EV -- "PSI >= 0.25" --> TRN["Airflow v3.4.1 Retrain DAG (Phase 16)"]
```

## 17.2 Real-Time vs. Batch vs. GPU Serving & Framework Selection

- **Real-Time API (FastAPI / KServe):** Synchronous `< 50–150 ms` p95 scoring (fraud check during checkout, churn banner). Use **dynamic batching** on GPU models (`Triton`/`KServe`) so concurrent requests fill matrix-multiply cores instead of running batch size `1`!
- **Batch Inference (Airflow / Spark / K8s `Job`):** Scoring 10M accounts nightly at `02:00` — dramatically cheaper on Spot nodes with zero tail-latency SLA!
- **Serving Framework Selection:**

| Framework | Strengths | Status (Dec 2026) |
| :--- | :--- | :--- |
| **FastAPI `0.168.x`** | Minimal, async, Pydantic validation, great for tabular/micro-models | Active standard |
| **BentoML** | Clean Python packaging, adaptive batching, easy container export | Active |
| **KServe `v0.17`** | CNCF K8s standard, canary traffic split, `LLMInferenceService` CRD | Active |
| **NVIDIA Triton / Ray Serve** | High-throughput multi-framework GPU serving & pipelines | Active |
| **TorchServe** | Legacy PyTorch server | **ARCHIVED Aug 7, 2025 — migrate off!** |

## 17.3 Monitoring, Data Drift vs. Concept Drift & Automated Retraining

- **Data Drift (`P(X)` shifts):** Input feature distributions move (e.g., sudden spike in support tickets after a bad release). Detectable **without waiting for ground-truth labels** via **PSI (Population Stability Index)** or KS test!
  - `PSI < 0.10`: **STABLE**
  - `0.10 <= PSI < 0.25`: **DRIFT_WARN** (alert ML team; investigate upstream schema/bug first!)
  - `PSI >= 0.25`: **DRIFT_CRITICAL** (auto-trigger Airflow retrain DAG + human review!)
- **Concept Drift (`P(Y|X)` shifts):** Same input features now map to a different outcome (e.g., economic shift changes fraud patterns). Requires **delayed ground-truth labels** joined back to logged `prediction_id`s to track rolling precision/recall/AUC!
- **Shadow Deployments & Rollback:** Always deploy `@challenger` in **shadow mode** (mirror live traffic, log predictions, discard response) before canary shifting real user decisions!

## 17.4 ML Serving Troubleshooting Playbook

| Symptom | Root Cause | Diagnostic Check | Fix |
| :--- | :--- | :--- | :--- |
| **High p99, low CPU (`< 30%`)** | Blocking sync inference inside `async def` FastAPI event loop | Measure event-loop lag + worker count | Use `def` endpoint (threadpool), process workers, or Triton |
| **Sudden `PSI = 0.85` spike** | Upstream unit bug (e.g., dollars → cents!) or null-fill shift | Inspect raw feature histograms vs training baseline | Fix data pipeline bug **before** blindly retraining on garbage! |
| **OOM on pod startup** | Loading model twice per Gunicorn/Uvicorn worker | Check `workers × model_ram` vs cgroup limit | Preload model (`--preload`) or share GPU server behind thin API |
| **Slow cold-start autoscaling** | Pulling 8 GB model weights from S3 on every scale-up | Measure pod startup probe duration | Keep 1 warm replica + local NVMe cache / model PVC |
