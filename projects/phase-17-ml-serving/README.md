# NexusFlow ML Model Serving & Drift Monitoring — Phase 17 Project

Loads **Phase 16's `@champion` model artifact**, serves `/predict`, `/healthz`, and Prometheus `/metrics`, computes **Population Stability Index (PSI)** drift scores triggering retraining alerts, and provides a production **FastAPI `0.168.x`** wrapper (`src/fastapi_app.py`).

```bash
python -m unittest discover -s tests -v
```
