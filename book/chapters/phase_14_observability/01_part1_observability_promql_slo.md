# Phase 14 — Monitoring, Logging and Observability

> **Verified Phase 14 Baseline (December 2026):**  
> **Prometheus:** **`v3.17.0`** (`3.13 LTS` branch) | **Grafana:** **`v13.4.1`** | **Loki:** **`v3.7.11`** | **OpenTelemetry Collector:** **`v0.167.0`**  
> **Companion Stack:** Jaeger (traces), Alertmanager, OpenSearch / ELK (compliance/full-text comparison)  
> **Companion Project:** `projects/phase-14-observability/`

---

## 14.1 Monitoring vs. Observability & The Three Telemetry Pillars

**Monitoring** answers *"Is a known threshold broken?"* (disk > 85%, HTTP 5xx > 1%). **Observability** answers *"Why is this unknown, novel failure happening right now?"* by correlating **high-cardinality structured signals** across every microservice hop.

| Pillar | What It Stores | Primary Cost Driver | NexusFlow Engine |
| :--- | :--- | :--- | :--- |
| **Metrics** | Numeric time-series (`counter`, `gauge`, `histogram`) | **Label cardinality** (never put `user_id`/`request_id` in labels!) | **Prometheus `v3.17.0`** + **Grafana `v13.4.1`** |
| **Logs** | Timestamped structured JSON event records | Ingestion volume + retention + indexing RAM | **Loki `v3.7.11`** (label-indexed) / **ELK–OpenSearch** (full-text) |
| **Traces** | Request DAG spans across services (`traceparent` W3C) | Spans/sec — mitigate with **tail-based sampling** (`1–5%` OK, `100%` errors!) | **OpenTelemetry `v0.167.0`** → **Jaeger** / **Langfuse `v4`** |

```mermaid
flowchart TB
    APP["Spring Boot (Micrometer) + FastAPI + Nodes + vLLM"] -- "OTLP gRPC :4317 / HTTP :4318" --> OTEL["OTel Collector v0.167.0 (memory_limiter + batch)"]
    OTEL -- "OTLP HTTP" --> PROM["Prometheus v3.17.0 (--web.enable-otlp-receiver)"]
    OTEL -- "OTLP HTTP" --> LOKI["Loki v3.7.11 (Low-Cost Log Chunks on S3)"]
    OTEL -- "OTLP gRPC" --> JGR["Jaeger / Tempo (Distributed Traces)"]
    PROM --> AM["Alertmanager (Group / Dedup / Route -> PagerDuty / Slack)"]
    PROM --> GRAF["Grafana v13.4.1 (Golden Signals, JVM, SLO Dashboards)"]
    LOKI --> GRAF
    JGR --> GRAF
```

## 14.2 PromQL, Golden Signals, JVM/Infra Metrics & ELK vs. Loki

- **Four Golden Signals (Google SRE):**
  1. **Latency** — always use **`histogram_quantile(0.99, ...)`**, *never* averages (averages hide 10-second tail outages!).
  2. **Traffic** — `sum(rate(http_server_requests_seconds_count[5m]))` (RPS).
  3. **Errors** — ratio of `5xx` (or semantic failures) over total requests.
  4. **Saturation** — cgroup v2 CPU/RAM/PSI, JVM GC pause %, DB connection pool %, GPU KV-cache %.
- **Essential Spring Boot JVM Metrics:** `jvm_memory_used_bytes{area="heap"}`, `jvm_gc_pause_seconds_max`, `hikaricp_connections_active` / `pending` (pool exhaustion silently causes timeouts with low CPU!), and `http_server_requests_seconds_bucket`.
- **Essential Infrastructure Metrics (node_exporter):** CPU idle/`iowait`, memory available, filesystem free bytes **AND free inodes**, network drops/retransmits, and `/proc/pressure/*` PSI stalls.
- **Loki `v3.7` vs. ELK / OpenSearch (Elasticsearch + Logstash + Kibana):**

| Dimension | **Grafana Loki `v3.7.11`** | **ELK / OpenSearch** |
| :--- | :--- | :--- |
| **Indexing Model** | Indexes **labels only** (`env`, `service`, `level`), compresses raw chunks in S3 | Inverted Lucene full-text index across every field |
| **Storage & RAM Cost** | **5–10× cheaper** for high-volume K8s logs | High JVM heap + SSD footprint |
| **Query Strength** | Fast scoped LogQL filters | Instant arbitrary full-text regex & SIEM/compliance analytics |
| **Best Role** | Default cloud-native Kubernetes log backend | Regulated audit/SIEM search & legacy Lucene teams |

## 14.3 SLIs, SLOs, SLAs & Multi-Window Burn-Rate Alerting

- **SLI** (measured ratio, e.g., `good_requests / total_requests`), **SLO** (internal target over 30 days, e.g., `99.95%` = `21.6 min` allowed downtime), **SLA** (external contractual penalty target, always looser than SLO, e.g., `99.9%`).
- **Why Naive Static Alerts Fail:** Alerting on `error_rate > 0.1%` for `1m` pages on every transient restart. Alerting on **multi-window burn rate** (`14.4×` budget consumed across *both* `1h` AND `5m` windows!) catches rapid outages within 2 minutes and resets automatically once recovered—eliminating pager fatigue!

```promql
# Fast-burn SEV-1 page for 99.9% SLO (error budget = 0.001)
(
  sum(rate(http_server_requests_seconds_count{status=~"5.."}[5m]))
    / sum(rate(http_server_requests_seconds_count[5m]))
) > (14.4 * 0.001)
and
(
  sum(rate(http_server_requests_seconds_count{status=~"5.."}[1h]))
    / sum(rate(http_server_requests_seconds_count[1h]))
) > (14.4 * 0.001)
```

## 14.4 Observability Pitfalls & Troubleshooting Playbook

| Symptom | Root Cause | Diagnostic Step | Fix |
| :--- | :--- | :--- | :--- |
| **Prometheus OOM / TSDB spike** | High-cardinality label (`user_id`, `path` with raw UUIDs) | Status → TSDB Status (`Top 10 series count`) | Normalize URL templates (`/orders/{id}`); drop high-card labels in OTel |
| **OTel Collector OOM kills** | Unbounded spike without `memory_limiter` | Collector logs + `otelcol_processor_refused_metric_points` | Keep `memory_limiter` **first** in every pipeline |
| **Traces disconnected across services** | W3C `traceparent` header dropped by proxy/Kafka | Inspect HTTP headers between hops | Forward `traceparent` in Spring RestClient/WebClient/FastAPI/Kafka |
| **Loki `429 Ingestion rate exceeded`** | Debug log loop or noisy health-check access logs | Loki distributor metrics + pod log volume | Suppress `/actuator/health` logs; sample info logs; rate-limit tenants |
| **Alert storm during AZ outage** | Missing Alertmanager `group_by` / `inhibit_rules` | Inspect Alertmanager UI silenced/grouped alerts | Group by `[alertname, service, env]`; inhibit child alerts on cluster down |
