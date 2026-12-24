# Phase 16 (Part 2) — Project 16, Exercises & Interview Prep

## 16.3 Project 16: Automated Training & Registry Pipeline (`projects/phase-16-mlops-training/`)
- **Executable stdlib pipeline (`src/train_pipeline.py`):** Loads deterministic churn dataset, computes SHA-256 dataset fingerprint, performs reproducible stratified split, trains logistic regression via gradient descent (zero external deps so it runs anywhere!), evaluates Accuracy/Precision/Recall/F1, enforces `F1 >= 0.80` promotion gate, and writes MLflow-shaped experiment run JSON + `@champion` registry pointer!
- **Companion orchestrators:** `dvc.yaml` (reproducible `prepare → train → evaluate` stages), `dags/nexus_churn_dag.py` (**Airflow `3.4.1` Task SDK** DAG), `pyproject.toml` (`uv` deps for `mlflow>=3.18`, `scikit-learn>=1.10`, `dvc>=3.67`).

## 16.4 Exercises & Interview Prep (Sections H & I)
- **Exercises:** (1) Run `python src/train_pipeline.py` twice and prove identical dataset hash & metrics; (2) raise `--min-f1 0.99` and verify promotion gate fails cleanly (`exit 2`); (3) add a `dvc.yaml` stage for feature validation; (4) inspect `dags/nexus_churn_dag.py` Airflow 3 Task SDK syntax.
- **Interview Q&A:**
  1. **Why isn't Git enough for ML versioning?** Git only tracks code; ML requires reproducing exact `(code SHA, dataset hash, hyperparameters, lockfile)` tuples—use **DVC + MLflow**!
  2. **What is training-serving skew and how do you prevent it?** Feature computation diverges between offline Python notebooks and online Java/FastAPI serving. Share one transformation library or Feature Store!
  3. **What is data leakage?** Accidentally exposing future or test-set statistics (e.g., fitting `StandardScaler` on the full dataset before splitting) producing inflated fake offline metrics that collapse in production!
  4. **Airflow 3 vs. Kubeflow?** Airflow 3 (`v3.4.1`) excels at data/SQL/scheduled retraining orchestration across systems; Kubeflow excels at Kubernetes-native distributed GPU training and ML-specific DAGs.
  5. **MLflow 3 model promotion change?** Use mutable **aliases** (`@champion`, `@challenger`) pointing to immutable registered model versions rather than deprecated fixed `Staging`/`Production` stages.
