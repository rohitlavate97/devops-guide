# NexusFlow Observability Platform — Phase 14 Project

Unified **OTel Collector `0.167.0` → Prometheus `v3.17.0` + Loki `3.7.11` + Jaeger + Grafana `13.4.1` + Alertmanager** stack with Golden Signals and multi-window **99.9% SLO burn-rate alerts**.

```bash
python scripts/validate_obs.py
docker compose up -d   # Grafana :3000 | Prometheus :9090 | Jaeger :16686
```
