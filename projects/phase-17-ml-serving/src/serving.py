#!/usr/bin/env python3
"""Zero-dependency ML inference API, Prometheus /metrics exporter, and PSI drift detector.

Consumes Phase 16's trained @champion JSON artifact directly (no unsafe pickle!).
"""

from __future__ import annotations

import json
import math
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Lock


def sigmoid(z: float) -> float:
    z = max(-30.0, min(30.0, z))
    return 1.0 / (1.0 + math.exp(-z))


def compute_psi(expected: list[float], actual: list[float], bins: int = 10) -> float:
    """Population Stability Index (PSI): <0.10 stable | 0.10-0.25 warn | >=0.25 drift/retrain."""
    if not expected or not actual:
        return 0.0
    lo = min(min(expected), min(actual))
    hi = max(max(expected), max(actual))
    if hi <= lo:
        return 0.0
    step = (hi - lo) / bins
    eps = 1e-4

    def hist_props(vals: list[float]) -> list[float]:
        counts = [0] * bins
        for v in vals:
            idx = min(bins - 1, max(0, int((v - lo) / step)))
            counts[idx] += 1
        n = len(vals)
        return [max(eps, c / n) for c in counts]

    e_p = hist_props(expected)
    a_p = hist_props(actual)
    return round(sum((a - e) * math.log(a / e) for e, a in zip(e_p, a_p)), 4)


def drift_status(psi: float) -> tuple[str, bool]:
    if psi >= 0.25:
        return "DRIFT_CRITICAL", True
    if psi >= 0.10:
        return "DRIFT_WARN", False
    return "STABLE", False


class ChurnModelServerState:
    def __init__(self, artifact_path: Path) -> None:
        self.artifact = json.loads(artifact_path.read_text(encoding="utf-8"))
        self.lock = Lock()
        self.predictions_total = 0
        self.high_risk_total = 0
        self.last_psi = 0.0

    def predict(self, tenure: float, tickets: float, usage: float) -> dict:
        means = self.artifact["scaler"]["means"]
        stds = self.artifact["scaler"]["stds"]
        weights = self.artifact["weights"]
        bias = self.artifact["bias"]
        raw = [tenure, tickets, usage]
        scaled = [(raw[i] - means[i]) / stds[i] for i in range(3)]
        prob = sigmoid(sum(w * x for w, x in zip(weights, scaled)) + bias)
        churn = prob >= 0.5
        with self.lock:
            self.predictions_total += 1
            if churn:
                self.high_risk_total += 1
        return {
            "model": self.artifact["model_name"],
            "alias": self.artifact["alias"],
            "churn_probability": round(prob, 4),
            "churn_predicted": churn,
        }

    def render_prometheus_metrics(self) -> str:
        with self.lock:
            total = self.predictions_total
            high = self.high_risk_total
            psi = self.last_psi
        return (
            "# HELP nexus_ml_predictions_total Total real-time churn predictions served.\n"
            "# TYPE nexus_ml_predictions_total counter\n"
            f'nexus_ml_predictions_total{{model="churn",alias="{self.artifact["alias"]}"}} {total}\n'
            "# HELP nexus_ml_high_risk_total Predictions flagged as churn risk.\n"
            "# TYPE nexus_ml_high_risk_total counter\n"
            f'nexus_ml_high_risk_total{{model="churn"}} {high}\n'
            "# HELP nexus_ml_drift_psi Latest Population Stability Index.\n"
            "# TYPE nexus_ml_drift_psi gauge\n"
            f'nexus_ml_drift_psi{{feature="tickets"}} {psi}\n'
        )


def make_handler(state: ChurnModelServerState):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, format: str, *args) -> None:  # noqa: A002
            return

        def _send_json(self, code: int, payload: dict) -> None:
            body = json.dumps(payload).encode("utf-8")
            self.send_response(code)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self) -> None:  # noqa: N802
            if self.path == "/healthz":
                self._send_json(200, {"status": "ok", "alias": state.artifact["alias"]})
                return
            if self.path == "/metrics":
                body = state.render_prometheus_metrics().encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "text/plain; version=0.0.4")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)
                return
            self._send_json(404, {"error": "not_found"})

        def do_POST(self) -> None:  # noqa: N802
            if self.path != "/predict":
                self._send_json(404, {"error": "not_found"})
                return
            length = int(self.headers.get("Content-Length", "0"))
            data = json.loads(self.rfile.read(length).decode("utf-8"))
            res = state.predict(float(data["tenure"]), float(data["tickets"]), float(data["usage"]))
            self._send_json(200, res)

    return Handler


def start_server(artifact_path: Path, port: int = 0) -> ThreadingHTTPServer:
    state = ChurnModelServerState(artifact_path)
    srv = ThreadingHTTPServer(("127.0.0.1", port), make_handler(state))
    srv.model_state = state  # type: ignore[attr-defined]
    return srv
