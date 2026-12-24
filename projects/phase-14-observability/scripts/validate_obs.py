#!/usr/bin/env python3
"""Offline validator for Phase 14 Observability stack."""

from __future__ import annotations

import sys
from pathlib import Path


def validate(root: Path) -> list[str]:
    errors: list[str] = []
    dc = (root / "docker-compose.yml").read_text(encoding="utf-8")
    for token in ("prom/prometheus:v3.17.0", "grafana/grafana:13.4.1", "grafana/loki:3.7.11", "0.167.0", "--web.enable-otlp-receiver"):
        if token not in dc:
            errors.append(f"docker-compose.yml: missing '{token}'")
    alerts = (root / "prometheus/alerts.yml").read_text(encoding="utf-8")
    for token in ("HighErrorBurnRateFast", "14.4 * 0.001", "histogram_quantile(0.99"):
        if token not in alerts:
            errors.append(f"alerts.yml: missing '{token}'")
    otel = (root / "otel/otel-collector-config.yaml").read_text(encoding="utf-8")
    for token in ("memory_limiter:", "batch:", "metrics:", "logs:", "traces:"):
        if token not in otel:
            errors.append(f"otel-collector-config.yaml: missing '{token}'")
    return errors


def main() -> int:
    errs = validate(Path(__file__).resolve().parent.parent)
    if errs:
        print("\n".join(errs), file=sys.stderr)
        return 1
    print("OK: Prometheus 3.17, Grafana 13.4, Loki 3.7, OTel 0.167, and SLO burn-rate alerts passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
