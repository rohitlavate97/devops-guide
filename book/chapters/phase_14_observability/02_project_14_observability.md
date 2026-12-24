# Phase 14 (Part 2) — Industry Project 14: Unified Observability Stack

```text
projects/phase-14-observability/
├── alertmanager/alertmanager.yml        # Alert routing, grouping & deduplication
├── docker-compose.yml                   # Prom 3.17, Grafana 13.4, Loki 3.7, OTel 0.167, Jaeger
├── otel/otel-collector-config.yaml      # Unified OTLP receivers, memory_limiter, batch & fan-out
├── prometheus/
│   ├── alerts.yml                       # Multi-window SLO burn-rate + p99 + disk rules
│   └── prometheus.yml                   # Scrape & rule configuration
├── scripts/validate_obs.py              # Offline stack policy validator
└── tests/test_obs.py                    # Automated unit test suite
```

## Unified OTel Pipeline (`projects/phase-14-observability/otel/otel-collector-config.yaml`)

```yaml
receivers:
  otlp:
    protocols:
      grpc: { endpoint: 0.0.0.0:4317 }
      http: { endpoint: 0.0.0.0:4318 }

processors:
  memory_limiter:
    check_interval: 5s
    limit_mib: 400
  batch:
    timeout: 5s
    send_batch_size: 1024

exporters:
  otlphttp/prometheus:
    endpoint: http://prometheus:9090/api/v1/otlp
  otlphttp/loki:
    endpoint: http://loki:3100/otlp
  otlp/jaeger:
    endpoint: jaeger:4317
    tls: { insecure: true }

service:
  pipelines:
    metrics: { receivers: [otlp], processors: [memory_limiter, batch], exporters: [otlphttp/prometheus] }
    logs:    { receivers: [otlp], processors: [memory_limiter, batch], exporters: [otlphttp/loki] }
    traces:  { receivers: [otlp], processors: [memory_limiter, batch], exporters: [otlp/jaeger] }
```

## Validation & Local Stack Launch

```bash
python projects/phase-14-observability/scripts/validate_obs.py
python -m unittest discover -s projects/phase-14-observability/tests -v

# Live local launch (requires Docker Engine)
docker compose -f projects/phase-14-observability/docker-compose.yml up -d
# Grafana: http://127.0.0.1:3000 | Prometheus: http://127.0.0.1:9090 | Jaeger: http://127.0.0.1:16686
```

- **Production TLS Note:** The local Compose OTel exporter uses `insecure: true` for isolated container-bridge testing. Enable **mTLS/TLS** between app agents, gateway collectors, and remote backends in production!
