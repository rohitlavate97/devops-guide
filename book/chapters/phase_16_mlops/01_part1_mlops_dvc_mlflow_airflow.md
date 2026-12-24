# Phase 16 — MLOps Fundamentals and Machine Learning Infrastructure

> **Verified Phase 16 Baseline (December 2026):**  
> **MLflow:** **`v3.18.2`** (aliases `@champion`/`@challenger` — replaces deprecated Stages!) | **Apache Airflow:** **`v3.4.1`** (decoupled Task SDK `airflow.sdk`, React UI!) | **PyTorch:** **`v2.16.0`** | **DVC:** **`v3.67.1`** | **scikit-learn:** **`v1.10.0`** | **Envs:** `uv 0.13.x`  
> **Companion Project:** `projects/phase-16-mlops-training/`

---

## 16.1 MLOps Lifecycle: Why ML Differs from Traditional Software (Topics 1–10)

Traditional software fails loudly when code breaks (`500`). **ML systems degrade silently** because quality depends on **Code + Data + Hyperparameters + Environment** (`model = f(code, data, params, env)`). **MLOps** brings DevOps reproducibility, CI/CD, versioning, and monitoring to all four axes!

```mermaid
flowchart LR
    RAW["Raw Data (S3 / Warehouse)"] --> DVC["DVC v3.67.1 (Hash Pointer in Git)"]
    DVC --> FEAT["Feature Engineering (Avoid Train/Serve Skew!)"]
    FEAT --> TRN["Training Pipeline (Airflow 3.4 / Kubeflow / PyTorch 2.16 / sklearn 1.10)"]
    TRN --> MLF["MLflow v3.18.2 (Experiment Tracking + Model Registry)"]
    MLF -- "Eval Gate F1 >= 0.80" --> CH["@champion Alias -> Phase 17 Serving!"]
```

- **Data Versioning (DVC `v3.67.1`):** Commits tiny `.dvc` MD5/SHA metadata pointers in Git while storing multi-GB `.parquet`/`.csv` datasets in **S3/object storage** (solving Phase 03's binary limit!).
- **MLflow `v3.18.2`:** Logs params, metrics, model signatures, artifacts, and SHA-256 dataset hashes. **Use `@champion` / `@challenger` model aliases** (legacy `Staging`/`Production` stages are deprecated!).
- **Feature Engineering:** Compute identical features for training and online inference (**Feature Store** like Feast/SageMaker Feature Store) to eliminate **training-serving skew** and **data leakage** (fit scalers strictly on the training split, *never* test data!).

## 16.2 Training, Tuning, Evaluation, Airflow 3 & Kubeflow (Topics 11–20)

- **Reproducibility Mandate:** Pin `uv.lock`, random seeds, exact dataset hash (`dvc.lock`), container image digest, and Git commit SHA.
- **Airflow `v3.4.1` vs. Kubeflow:** **Airflow 3** (Task SDK, React UI, event-driven assets) excels at ETL, tabular retraining schedules, and batch orchestration; **Kubeflow Pipelines** excels at Kubernetes-native distributed GPU training jobs (`PyTorchJob`, `DRA`).
- **Evaluation Gate:** Always compare `@challenger` against current `@champion` on a **held-out slice** (plus fairness/subgroup checks!) before promotion—accuracy alone misleads on imbalanced fraud/churn datasets (**use Precision/Recall/F1/PR-AUC!**).
