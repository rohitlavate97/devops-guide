# NexusFlow MLOps Training & Experiment Tracking — Phase 16 Project

Reproducible zero-dep churn classifier (`src/train_pipeline.py`) with SHA-256 dataset hashing, train-only normalization, `F1 >= 0.80` `@champion` gate, `dvc.yaml`, and **Airflow `3.4.1` Task SDK** DAG (`dags/nexus_churn_dag.py`).

```bash
python -m unittest discover -s tests -v
python src/train_pipeline.py --min-f1 0.80 --out-dir /tmp/nexus-p16
```
