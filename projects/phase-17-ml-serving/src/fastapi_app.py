"""Production FastAPI 0.168.x wrapper blueprint (install: uv add fastapi uvicorn pydantic)."""

from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import PlainTextResponse
from pydantic import BaseModel, Field

from .serving import ChurnModelServerState

app = FastAPI(title="NexusFlow Churn Inference API", version="0.1.0")
_state = ChurnModelServerState(Path("artifacts/model_registry.json"))


class PredictRequest(BaseModel):
    tenure: float = Field(ge=0.0, le=240.0)
    tickets: float = Field(ge=0.0, le=500.0)
    usage: float = Field(ge=0.0, le=1.0)


@app.get("/healthz")
def healthz() -> dict:
    return {"status": "ok", "alias": _state.artifact["alias"]}


@app.post("/predict")
def predict(req: PredictRequest) -> dict:
    return _state.predict(req.tenure, req.tickets, req.usage)


@app.get("/metrics", response_class=PlainTextResponse)
def metrics() -> str:
    return _state.render_prometheus_metrics()
