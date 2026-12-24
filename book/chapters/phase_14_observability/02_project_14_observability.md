# Phase 14 (Part 2) — Industry Project 14: Enterprise Observability Stack (`projects/phase-14-observability/`)

- **Artifacts:** `docker-compose.yml` (Prometheus `v3.17.0`, Grafana `v13.4.1`, Loki `v3.7.11`, OTel Collector `v0.167.0`, Jaeger, Alertmanager), `prometheus/prometheus.yml`, `prometheus/alerts.yml` (High Error Burn Rate + High p99 Latency + Disk <15% + OOM alert!), `otel/otel-collector-config.yaml`, `alertmanager/alertmanager.yml`, `scripts/validate_obs.py`.
- **Execution:** `docker compose up -d` on a Docker host → Grafana on `127.0.0.1:3000`, Prometheus on `127.0.0.1:9090`, Jaeger on `127.0.0.1:16686`. Offline check: `python scripts/validate_obs.py`.
