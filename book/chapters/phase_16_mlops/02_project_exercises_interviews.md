# Phase 16 (Part 2) — Project 16, Exercises & Interview Prep

## 16.3 Industry Project 16: Reproducible Churn Training Pipeline (`projects/phase-16-mlops-training/`)

```text
projects/phase-16-mlops-training/
├── dags/nexus_churn_dag.py         # Airflow v3.4.1 Task SDK DAG
├── dvc.yaml                        # Reproducible DVC pipeline definition
├── params.yaml                     # Hyperparameters & min_f1 promotion gate
├── pyproject.toml                  # Dependency specification
├── src/train_pipeline.py           # Zero-dep logistic regression + SHA-256 + F1 gate
└── tests/test_mlops.py             # Reproducibility + gate-rejection unit tests
```

### Key Pipeline Guarantees (`src/train_pipeline.py`)

```python
def fit_scaler(x_train: list[list[float]]) -> tuple[list[float], list[float]]:
    """Fit mean/std strictly on training split (NO test-set data leakage!)."""
    cols = len(x_train[0])
    means = [sum(r[j] for r in x_train) / len(x_train) for j in range(cols)]
    stds = [
        math.sqrt(sum((r[j] - means[j]) ** 2 for r in x_train) / len(x_train)) or 1.0
        for j in range(cols)
    ]
    return means, stds

def run_pipeline(out_dir: Path, *, seed: int = 42, lr: float = 0.15, epochs: int = 200, min_f1: float = 0.80):
    rows = generate_dataset(seed=seed)
    data_hash = dataset_sha256(rows)
    split = int(len(rows) * 0.8)
    train_rows, test_rows = rows[:split], rows[split:]
    means, stds = fit_scaler([r[0] for r in train_rows])
    w, b = train_logreg(scale([r[0] for r in train_rows], means, stds), [r[1] for r in train_rows], lr=lr, epochs=epochs)
    metrics = evaluate(scale([r[0] for r in test_rows], means, stds), [r[1] for r in test_rows], w, b)
    promoted = metrics.f1 >= min_f1
    # Saves scaler + weights + bias + dataset_sha256 + alias ('champion' / 'rejected')
```

### Run & Verify Locally

```bash
python projects/phase-16-mlops-training/src/train_pipeline.py --out-dir /tmp/ml-smoke
python -m unittest discover -s projects/phase-16-mlops-training/tests -v
```

- **Smoke run verified:** Fixed seed `42` yields deterministic `dataset_sha256="a885d3d4d5e0d7be"`, `f1=0.9444`, promoting `alias="champion"` at `min_f1=0.80` and **rejecting** promotion when `min_f1=0.9999`.

## 16.4 Exercises (Section H)
- **Beginner:** (1) Run `train_pipeline.py` twice with `--seed 42` and verify identical `dataset_sha256` & `f1`; (2) lower `min_f1` vs raise `min_f1=0.9999` and observe exit code `2`.
- **Intermediate:** (3) Break the scaler intentionally by fitting on `rows` (train+test) to observe data leakage risk; (4) inspect `dags/nexus_churn_dag.py` (`airflow.sdk`).
- **Advanced:** (5) Swap local JSON registry writes for a real **MLflow `v3.18.2`** tracking server backed by PostgreSQL + S3; (6) configure **DVC `v3.67.1`** S3 remote with IAM OIDC credentials.

## 16.5 Interview Preparation (Section I)
1. **What is training-serving skew?** Accuracy loss when offline training features differ subtly from online serving features (e.g., different null imputation, timezone handling, or scaling). Fix by packaging transforms inside the model artifact or using a shared feature store!
2. **Why store DVC hashes in Git instead of committing `.csv`/`.parquet` blobs?** Git stores full diffs forever in `.git/objects` — large binaries bloat clones to gigabytes and break CI. DVC tracks lightweight SHA-256 pointers while storing blobs in S3.
3. **Why did MLflow replace `Staging`/`Production` stages with aliases?** Fixed stages forced a 1-model-per-stage bottleneck; aliases (`@champion`, `@challenger`, `@canary`) allow arbitrary flexible deployment workflows and clean rollback pointers.
4. **How do you split time-series/fraud datasets safely?** Always split **chronologically** (train on past, test on future) — random K-fold leaks future trends into the past!
5. **When choose Kubeflow over Airflow `v3.4`?** Choose Kubeflow when most workloads are multi-tenant containerized GPU deep-learning jobs on EKS; choose Airflow when orchestrating SQL/ETL warehouses, Python scripts, and hybrid batch jobs together.
