# Phase 17 (Part 2) — Project 17, Exercises & Interview Prep

## 17.5 Industry Project 17: Live ML Inference & PSI Drift API (`projects/phase-17-ml-serving/`)

```text
projects/phase-17-ml-serving/
├── src/serving.py          # Zero-dep HTTP server (/predict, /healthz, /metrics) + PSI detector
├── src/fastapi_app.py      # Production FastAPI 0.168.x wrapper (syntax-verified via py_compile)
└── tests/test_ml_serving.py # Trains P16 model -> serves /predict -> verifies /metrics & PSI drift
```

### Core Drift Math (`src/serving.py`)

```python
def compute_psi(expected: list[float], actual: list[float], bins: int = 10) -> float:
    """Population Stability Index (PSI): <0.10 stable | 0.10-0.25 warn | >=0.25 drift/retrain."""
    if not expected or not actual:
        return 0.0
    lo, hi = min(min(expected), min(actual)), max(max(expected), max(actual))
    if hi <= lo:
        return 0.0
    step, eps = (hi - lo) / bins, 1e-4

    def hist_props(vals: list[float]) -> list[float]:
        counts = [0] * bins
        for v in vals:
            counts[min(bins - 1, max(0, int((v - lo) / step)))] += 1
        return [max(eps, c / len(vals)) for c in counts]

    e_p, a_p = hist_props(expected), hist_props(actual)
    return round(sum((a - e) * math.log(a / e) for e, a in zip(e_p, a_p)), 4)
```

### Run & Verify Locally

```bash
python -m unittest discover -s projects/phase-17-ml-serving/tests -v
python -m py_compile projects/phase-17-ml-serving/src/fastapi_app.py
```

- **Verified offline:** `test_ml_serving.py` trains Phase 16's real `@champion` artifact, serves live HTTP `POST /predict` & `GET /metrics` (Prometheus exposition format), and proves `compute_psi()` flips `STABLE → DRIFT_CRITICAL` (`should_retrain=True`).

## 17.6 Exercises (Section H)
- **Beginner:** (1) Run `test_ml_serving.py` and inspect sample `/metrics` output; (2) explain why Phase 17 loads JSON weights instead of `pickle`.
- **Intermediate:** (3) Add a `/predict/batch` endpoint scoring 100 rows in one request; (4) test `compute_psi()` with mild shift (`0.10–0.25`) vs severe shift (`>= 0.25`).
- **Advanced:** (5) Wrap `fastapi_app.py` in a non-root Debian Slim Dockerfile with KServe `v0.17` `InferenceService` canary split (`90/10`) and Evidently AI daily report job.

## 17.7 Interview Preparation (Section I)
1. **Why avoid `pickle` for untrusted model artifacts?** Python `pickle` executes arbitrary code during `pickle.load()` via `__reduce__`. Prefer **Safetensors**, **ONNX**, or JSON parameter exports.
2. **Data drift vs. concept drift?** Data drift changes input distribution `P(X)` (catchable immediately with PSI/KS); concept drift changes target relationship `P(Y|X)` (requires delayed ground-truth labels!).
3. **Should every `PSI >= 0.25` alert immediately auto-retrain in production?** **No!** First verify upstream schema/data quality (a unit conversion bug triggers massive PSI and poisoning a retrained model causes outage!). Trigger a candidate DAG run for human/shadow evaluation, never blind auto-promote!
4. **Why is TorchServe avoided on new builds?** PyTorch archived **TorchServe on August 7, 2025** — migrate to **KServe `v0.17`**, **Triton**, **BentoML**, or **Ray Serve**.
5. **FastAPI `async def` vs `def` for CPU-bound inference?** A blocking CPU model inside `async def` freezes the entire Uvicorn event loop for all concurrent requests! Use plain `def` (runs in threadpool) or offload to a dedicated model-serving process.
