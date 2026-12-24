# Phase 16 — MLOps Fundamentals and Machine Learning Infrastructure

> **Verified Phase 16 Baseline (December 2026):**  
> **Experiment Tracking & Registry:** **MLflow `v3.18.2`** (`@champion` / `@challenger` aliases — legacy `Staging`/`Production` stages deprecated!)  
> **Orchestration & Data:** **Apache Airflow `v3.4.1`** (`airflow.sdk` Task SDK!) | **DVC `v3.67.1`** | **Kubeflow** (K8s-native alternative)  
> **ML Frameworks:** **PyTorch `v2.16.0`** | **scikit-learn `v1.10.0`** | **Python `3.14`/`3.13` + `uv`**  
> **Companion Project:** `projects/phase-16-mlops-training/`

---

## 16.1 Why Classical DevOps Isn't Enough for ML Systems

Traditional software behavior equals **`Code + Config`**. Machine learning behavior equals **`Code + Data + Hyperparameters + Random Seed + Environment`**. That creates four failure modes standard CI/CD misses:

1. **Silent Data Drift:** A code deployment didn't change, yet shifting customer behavior degrades revenue/fraud recall quietly!
2. **Data Leakage:** Computing feature scaling (`mean`/`std`) across the *entire* dataset before splitting inflates offline F1 while crashing in production!
3. **Training-Serving Skew:** Computing a feature slightly differently in SQL/Spark offline vs. Java/FastAPI online ruins accuracy silently.
4. **Unreproducible Models:** Overwriting `model.pkl` on S3 with no dataset SHA-256 hash or seed makes regulatory audits and rollbacks impossible.

```mermaid
flowchart TB
    RAW[("Raw Data (S3 / Warehouse)")] --> DVC["DVC v3.67.1 (Git Pointer Hash -> S3 Blob)"]
    DVC --> DAG["Airflow v3.4.1 / Kubeflow Training DAG"]
    DAG --> FEAT["Feature Engineering (Train-Only Scaler, No Leakage!)"]
    FEAT --> TRN["Training (PyTorch v2.16 / scikit-learn v1.10, Fixed Seed)"]
    TRN --> EVAL["Evaluation Gate (F1 >= 0.80, Slice Fairness, Baseline Diff)"]
    EVAL --> MLF["MLflow v3.18.2 Registry (@challenger -> @champion)"]
    MLF -- "Approved Artifact + SHA-256" --> SRV["Phase 17 Model Serving"]
```

## 16.2 Core MLOps Stack: DVC, MLflow, Airflow & Kubeflow

- **Python Environments (`uv` + Lockfiles):** Never run `pip install torch scikit-learn` unpinned in notebooks! Lock exact wheel hashes (`uv.lock` / `pyproject.toml`) and use **Debian Slim / CUDA** bases (never Alpine `musl` for C-extension ML wheels!).
- **Data Versioning (`DVC v3.67.1`):** Git chokes on 10 GB Parquet files. DVC stores tiny `.dvc` pointer JSON/YAML hashes in Git while pushing large datasets to **S3** (`dvc.yaml` defines reproducible stages + `params.yaml` hyperparameters).
- **Experiment Tracking & Registry (`MLflow v3.18.2`):** Logs params, metrics, artifacts, dataset fingerprints, and lineage. **Use model aliases (`@champion`, `@challenger`, `@archived`)** instead of removed/deprecated stage labels!
- **Feature Engineering & Reproducibility:** Always fit imputers/encoders/scalers **strictly on the training split** (`fit_scaler(x_train)`), save scaler parameters inside the model artifact itself (prevents training-serving skew!), and pin random seeds across Python/NumPy/PyTorch.
- **Hyperparameter Tuning:** Use Bayesian/early-stopping search (**Optuna** / Ray Tune) instead of brute-force grid search to avoid burning GPU hours on dead configurations.

### Airflow `v3.4.1` vs. Kubeflow Pipelines

| Criteria | **Apache Airflow `v3.4.1`** | **Kubeflow Pipelines** |
| :--- | :--- | :--- |
| **Core Strength** | Mature SQL/ETL/Spark + ML scheduling (`airflow.sdk` Task SDK) | Native per-step Kubernetes pods with GPU quotas & isolation |
| **Ops Footprint** | Scheduler + API Server + Workers + Metadata DB | Full K8s platform (Istio/Argo Workflows dependencies) |
| **Best Fit** | Teams already running data warehouses & batch ETL | Heavy multi-tenant GPU deep-learning platforms on EKS |

## 16.3 Production MLOps Troubleshooting & Failure Modes

| Symptom | Root Cause | Diagnostic Check | Fix |
| :--- | :--- | :--- | :--- |
| **Offline F1 `0.99`, Prod F1 `0.61`** | **Data leakage** (scaler/target leaked across split) or time-split error | Audit split order (time-based vs random!) & scaler fit | Fit transforms *strictly* on `x_train`; save inside pipeline bundle |
| **Cannot reproduce last month's model** | Missing dataset hash, unpinned wheels, or unseeded RNG | Diff `model_registry.json` / MLflow `dataset_sha256` + `uv.lock` | Track data with DVC + log seed/commit/lockfile hash in MLflow |
| **Airflow DAG hangs / OOMs worker** | Training giant model directly inside scheduler/tiny Python worker | Inspect Airflow task logs & memory cgroup | Offload heavy GPU training to EKS `KubernetesPodOperator` / Ray |
| **Broken model after dependency bump** | Pickling class instances across incompatible `scikit-learn` versions | Deserialize inside CI smoke test | Prefer ONNX/Safetensors or pin exact serving == training versions |
