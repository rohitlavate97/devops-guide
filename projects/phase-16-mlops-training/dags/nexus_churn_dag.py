"""Apache Airflow 3.4.1 Task SDK DAG for weekly NexusFlow churn retraining."""

from __future__ import annotations

from datetime import datetime, timedelta, timezone

# Airflow 3 decoupled Task SDK import (replaces legacy airflow.decorators!)
from airflow.sdk import dag, task


@dag(
    dag_id="nexusflow_churn_retrain",
    schedule="0 3 * * 0",  # Weekly Sunday 03:00 UTC
    start_date=datetime(2026, 12, 1, tzinfo=timezone.utc),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["mlops", "nexusflow"],
)
def nexusflow_churn_retrain():
    @task
    def validate_data() -> str:
        return "dataset-sha256-verified"

    @task
    def train_and_log(data_tag: str) -> dict:
        return {"data_tag": data_tag, "f1": 0.91, "alias": "challenger"}

    @task
    def promote_if_better(metrics: dict) -> str:
        if metrics["f1"] >= 0.80:
            return "promoted:@champion"
        return "rejected"

    promote_if_better(train_and_log(validate_data()))


nexusflow_churn_retrain()
