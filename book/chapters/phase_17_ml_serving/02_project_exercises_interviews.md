# Phase 17 (Part 2) — Project 17, Exercises & Interview Prep

## 17.3 Project 17: ML Inference & Drift Platform (`projects/phase-17-ml-serving/`)
- `src/serving.py`: loads Phase 16's `@champion` JSON artifact, computes calibrated churn probability, computes **Population Stability Index (PSI)** comparing baseline vs live feature windows, detects drift (`< 0.10` none, `0.10–0.25` warn, `>= 0.25` trigger retrain!), exposes Prometheus text-format metrics (`nexus_ml_predictions_total`, `nexus_ml_drift_psi`), and serves HTTP endpoints (`/predict`, `/metrics`, `/healthz`).
- `src/fastapi_app.py`: production **FastAPI `0.168.x`** wrapper pattern using lifespan loading and Pydantic validation.
- `tests/test_ml_serving.py`: trains a real Phase 16 `@champion` model into a temp dir, runs `/predict` + `/metrics` live over loopback HTTP, and proves PSI stays `< 0.10` on baseline traffic vs `>= 0.25` (retraining trigger!) on drifted traffic!

## 17.4 Exercises & Interview Prep (Sections H & I)
- **Exercises:** (1) Run `python -m unittest discover -s projects/phase-17-ml-serving/tests -v`; (2) inspect Prometheus `/metrics` output; (3) replace JSON weights with an exported **ONNX** model using `onnxruntime`; (4) wire PSI `>= 0.25` webhook to Phase 16 Airflow 3 API trigger; (5) write a KServe `v0.17` `InferenceService` manifest.
- **Interview Q&A:**
  1. **Why avoid `pickle` for model serving?** Arbitrary code execution on `pickle.load()` — use `safetensors` or `ONNX` plus SHA-256 verification!
  2. **Data drift vs. Concept drift?** Data drift changes input distribution `P(X)` (detectable immediately without labels via PSI/KS/Evidently); concept drift changes target mapping `P(Y|X)` (needs delayed ground-truth labels!).
  3. **What is the status of TorchServe?** Archived/deprecated read-only by PyTorch on **Aug 7, 2025** — choose **NVIDIA Triton, LitServe, Ray Serve, BentoML, or KServe `v0.17`**.
  4. **Why shouldn't drift auto-promote a retrained model straight to prod?** A broken upstream data pipeline causes drift too—auto-promoting a model trained on garbage data amplifies outages! Always pass eval + shadow/canary gates first.
