# Phase 14 — Monitoring, Logging and Observability

> **Verified Phase 14 Baseline (December 2026):**  
> **Prometheus:** **`v3.17.0`** (`3.13 LTS` branch — native OTLP & histograms!) | **Grafana:** **`v13.4.1`** | **Loki:** **`v3.7.11`** | **OpenTelemetry Collector:** **`v0.167.0`**  
> **Companion Project:** `projects/phase-14-observability/`

---

## 14.1 Three Pillars + OpenTelemetry Architecture (Topics 1–4, 13–15)

**Monitoring** answers *"Is it broken?"* **Observability** answers *"Why is this specific tenant's checkout slow?"* by correlating **Metrics** (Prometheus), **Logs** (Loki / ELK), and **Distributed Traces** (OTel → Jaeger/Tempo) via a shared **`trace_id`**.

```mermaid
flowchart LR
    APPS["Spring Boot (Micrometer) / FastAPI / Nginx"] -- "OTLP gRPC :4317" --> OTEL["OpenTelemetry Collector v0.167.0"]
    OTEL --> PROM["Prometheus v3.17.0 (Metrics + PromQL)"]
    OTEL --> LOKI["Loki v3.7.11 (Indexed-Label Logs)"]
    OTEL --> JAE["Jaeger / Tempo (Distributed Traces)"]
    PROM & LOKI & JAE --> GRAF["Grafana v13.4.1 (Unified Dashboards + Trace->Log!)"]
    PROM --> AM["Alertmanager (Routing / Deduplication / Silences)"]
    AM --> PAGE["PagerDuty / Slack"]
```

## 14.2 PromQL, Golden Signals, JVM & Infra Metrics, ELK vs. Loki (Topics 5–12, 16–20)

- **Four Golden Signals (Google SRE):** **Latency** (p50/p95/p99, NOT averages!), **Traffic** (`req/s`), **Errors** (`5xx / total`), **Saturation** (CPU/RAM/disk/queue depth/GPU VRAM!).
- **High-Signal PromQL Examples:**
  ```promql
  # 5m error ratio (%)
  sum(rate(http_server_requests_seconds_count{status=~"5.."}[5m]))
    / sum(rate(http_server_requests_seconds_count[5m]))

  # p99 request latency (seconds)
  histogram_quantile(0.99, sum by (le) (rate(http_server_requests_seconds_bucket[5m])))
  ```
- **Cardinality Warning:** **NEVER** put `user_id`, `order_id`, `request_id`, or raw URLs in Prometheus labels — unbounded cardinality OOMs Prometheus! High-cardinality IDs belong in **logs & traces**.
- **ELK vs. Loki:** **Elasticsearch/Logstash/Kibana** indexes full log text (fast ad-hoc search, heavy RAM/storage cost!). **Loki** indexes *only stream labels* (cheaper object storage, great paired with `trace_id` pivots in Grafana!).
- **JVM Metrics (Micrometer):** watch `jvm_memory_used_bytes{area="heap"}`, GC pause rate/duration, HikariCP pending connections, and thread-pool saturation.

## 14.3 SLIs, SLOs, SLAs & Multi-Window Burn-Rate Alerts (Topics 21–24)

| Term | Meaning | Example |
| :--- | :--- | :--- |
| **SLI** | Measured indicator of user experience | % of `/api/v1/orders` returning `< 500` in `< 500ms` |
| **SLO** | Internal reliability target (creates **error budget**!) | **99.9%** monthly (`~43.8 min` downtime budget) |
| **SLA** | Legal/contractual customer commitment with penalties | **99.5%** (strictly looser than internal SLO!) |

**Alert on symptoms (SLO burn rate), NOT noisy causes!** A fast-burn alert (`14.4×` budget consumed over 1h AND 5m) pages immediately; slow burn (`3×` over 6h) opens a ticket during business hours!
