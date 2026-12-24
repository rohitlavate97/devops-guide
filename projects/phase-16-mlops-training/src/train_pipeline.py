#!/usr/bin/env python3
"""Zero-dependency reproducible ML training, evaluation & @champion registry gate.

Trains a binary logistic-regression churn classifier with fixed seed, SHA-256 dataset
fingerprint, train-only normalization (prevents data leakage!), F1 evaluation gate,
and MLflow-compatible JSON run/registry artifacts.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import random
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path


@dataclass(frozen=True)
class EvalMetrics:
    accuracy: float
    precision: float
    recall: float
    f1: float


def generate_dataset(n: int = 240, seed: int = 42) -> list[tuple[list[float], int]]:
    rng = random.Random(seed)
    rows: list[tuple[list[float], int]] = []
    for _ in range(n):
        tenure = rng.uniform(1.0, 36.0)
        tickets = rng.uniform(0.0, 12.0)
        usage = rng.uniform(0.1, 1.0)
        # Underlying risk signal: short tenure + many support tickets + low usage -> churn
        score = -0.10 * tenure + 0.55 * tickets - 2.4 * usage + 1.2 + rng.gauss(0.0, 0.95)
        label = 1 if score > 0.0 else 0
        rows.append(([tenure, tickets, usage], label))
    return rows


def dataset_sha256(rows: list[tuple[list[float], int]]) -> str:
    payload = json.dumps(rows, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def fit_scaler(x_train: list[list[float]]) -> tuple[list[float], list[float]]:
    """Fit mean/std strictly on training split (NO test-set data leakage!)."""
    cols = len(x_train[0])
    means = [sum(r[j] for r in x_train) / len(x_train) for j in range(cols)]
    stds = [
        math.sqrt(sum((r[j] - means[j]) ** 2 for r in x_train) / len(x_train)) or 1.0
        for j in range(cols)
    ]
    return means, stds


def scale(rows: list[list[float]], means: list[float], stds: list[float]) -> list[list[float]]:
    return [[(r[j] - means[j]) / stds[j] for j in range(len(means))] for r in rows]


def sigmoid(z: float) -> float:
    z = max(-30.0, min(30.0, z))
    return 1.0 / (1.0 + math.exp(-z))


def train_logreg(x: list[list[float]], y: list[int], lr: float = 0.15, epochs: int = 200) -> tuple[list[float], float]:
    n, d = len(x), len(x[0])
    w = [0.0] * d
    b = 0.0
    for _ in range(epochs):
        dw = [0.0] * d
        db = 0.0
        for xi, yi in zip(x, y):
            pred = sigmoid(sum(wj * xij for wj, xij in zip(w, xi)) + b)
            err = pred - yi
            for j in range(d):
                dw[j] += err * xi[j]
            db += err
        w = [wj - lr * (dwj / n) for wj, dwj in zip(w, dw)]
        b -= lr * (db / n)
    return w, b


def evaluate(x: list[list[float]], y: list[int], w: list[float], b: float) -> EvalMetrics:
    tp = fp = tn = fn = 0
    for xi, yi in zip(x, y):
        pred = 1 if sigmoid(sum(wj * xij for wj, xij in zip(w, xi)) + b) >= 0.5 else 0
        if pred == 1 and yi == 1:
            tp += 1
        elif pred == 1 and yi == 0:
            fp += 1
        elif pred == 0 and yi == 0:
            tn += 1
        else:
            fn += 1
    acc = (tp + tn) / max(1, len(y))
    prec = tp / max(1, tp + fp)
    rec = tp / max(1, tp + fn)
    f1 = (2 * prec * rec) / max(1e-9, prec + rec)
    return EvalMetrics(round(acc, 4), round(prec, 4), round(rec, 4), round(f1, 4))


def run_pipeline(out_dir: Path, *, seed: int = 42, lr: float = 0.15, epochs: int = 200, min_f1: float = 0.80) -> tuple[bool, dict]:
    rows = generate_dataset(seed=seed)
    data_hash = dataset_sha256(rows)
    split = int(len(rows) * 0.8)
    train_rows, test_rows = rows[:split], rows[split:]
    x_tr, y_tr = [r[0] for r in train_rows], [r[1] for r in train_rows]
    x_te, y_te = [r[0] for r in test_rows], [r[1] for r in test_rows]

    means, stds = fit_scaler(x_tr)
    w, b = train_logreg(scale(x_tr, means, stds), y_tr, lr=lr, epochs=epochs)
    metrics = evaluate(scale(x_te, means, stds), y_te, w, b)
    promoted = metrics.f1 >= min_f1

    out_dir.mkdir(parents=True, exist_ok=True)
    record = {
        "ts": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "model_name": "nexusflow-churn-logreg",
        "version": 1,
        "alias": "champion" if promoted else "rejected",
        "dataset_sha256": data_hash,
        "params": {"seed": seed, "lr": lr, "epochs": epochs, "min_f1": min_f1},
        "metrics": asdict(metrics),
        "weights": [round(val, 6) for val in w],
        "bias": round(b, 6),
        "scaler": {"means": [round(v, 6) for v in means], "stds": [round(v, 6) for v in stds]},
    }
    (out_dir / "metrics.json").write_text(json.dumps(asdict(metrics), indent=2), encoding="utf-8")
    (out_dir / "model_registry.json").write_text(json.dumps(record, indent=2), encoding="utf-8")
    return promoted, record


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--lr", type=float, default=0.15)
    parser.add_argument("--epochs", type=int, default=200)
    parser.add_argument("--min-f1", type=float, default=0.80)
    parser.add_argument("--out-dir", default="artifacts")
    args = parser.parse_args()

    promoted, rec = run_pipeline(Path(args.out_dir), seed=args.seed, lr=args.lr, epochs=args.epochs, min_f1=args.min_f1)
    print(json.dumps({"promoted": promoted, "alias": rec["alias"], "dataset_sha256": rec["dataset_sha256"][:16], "metrics": rec["metrics"]}))
    return 0 if promoted else 2


if __name__ == "__main__":
    raise SystemExit(main())
