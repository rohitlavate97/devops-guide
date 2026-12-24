# Phase 17 — ML Model Serving, Inference and Monitoring

> **Verified Phase 17 Baseline (December 2026):**  
> **FastAPI:** **`0.168.x`** | **KServe:** **`v0.17`** (`LLMInferenceService` CRD + KV-cache-aware routing!) | **BentoML:** active | **TorchServe:** **ARCHIVED / DEPRECATED (Aug 7, 2025!)** → use **Triton / LitServe / Ray Serve / KServe / BentoML** | **Evidently AI:** active (`evidently.future` APIs)  
> **Companion Project:** `projects/phase-17-ml-serving/`

---

## 17.1 Serialization, Serving Patterns & GPU Inference (Topics 1–10)

- **Safe Serialization:** **Prefer `safetensors` and `ONNX`** over Python `pickle`/`joblib`! Untrusted `pickle.load()` executes **arbitrary Python code (RCE)**! Always verify SHA-256 digests before loading model artifacts.
- **Real-Time vs. Batch Inference:**
  - **Real-time REST/gRPC** (FastAPI, BentoML, KServe): low latency (`< 50ms`), HPA autoscaling on req/s or GPU utilization, shadow/canary deploys.
  - **Batch inference** (Airflow 3 / Spark / Ray): offline nightly scoring written to DB/S3 (far cheaper when sub-second freshness isn't needed!).
- **Serving Frameworks (2026 Landscape):**
  - **FastAPI (`0.168.x`):** lightweight custom Python APIs, glue, small tabular/embedding services.
  - **BentoML:** packaging multi-model pipelines + dynamic batching (works with vLLM/Triton/TensorRT-LLM).
  - **KServe `v0.17` (Kubernetes):** standardized `InferenceService` + GenAI-first **`LLMInferenceService` CRD** (disaggregated prefill-decode, KV-cache-aware routing, scale-to-zero!).
  - **TorchServe (RETIRED Aug 7, 2025!):** archived read-only by PyTorch—**do NOT start new projects on TorchServe**; migrate existing ones to **NVIDIA Triton**, **LitServe**, or **Ray Serve**!

## 17.2 Drift Detection, Evidently AI, Prometheus & Retraining Triggers (Topics 11–20)

```mermaid
flowchart LR
    REQ["Inference Requests"] --> API["FastAPI / KServe v0.17 (@champion)"]
    API --> PROM["Prometheus v3.17 (/metrics: latency, error, pred_dist)"]
    API --> LOG["Feature & Prediction Logs (S3 / Loki)"]
    LOG --> DRIFT["Drift Monitor (Evidently AI / PSI / KS Test)"]
    DRIFT -- "PSI >= 0.25 -> Data Drift!" --> RETR["Trigger Airflow 3 Retrain DAG (Phase 16!)"]
    RETR --> GATE["Eval Gate -> Promote @challenger -> @champion"]
```

- **Data Drift (Covariate Shift):** input feature distribution `P(X)` shifts (e.g., new user region or broken upstream sensor). Measured via **PSI (Population Stability Index)**: `< 0.10` stable, `0.10–0.25` moderate shift (warn), **`>= 0.25` significant drift (investigate/retrain!)** — also KS-test / Evidently AI.
- **Concept Drift:** relationship `P(Y|X)` changes even if inputs look identical (e.g., fraudsters change tactics!). Requires **delayed ground-truth labels** + rolling Precision/Recall/F1 tracking!
- **Automated Retraining Rule:** **Never auto-deploy retrained models straight to prod blindly!** Drift triggers the Phase 16 Airflow DAG → produces `@challenger` → passes eval + shadow test → promotes to `@champion`!
