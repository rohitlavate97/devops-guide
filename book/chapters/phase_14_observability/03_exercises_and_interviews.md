# Phase 14 (Part 3) — Exercises and Interview Preparation

## 14.4 Exercises (Section H)
- **Beginner:** (1) Define Golden Signals for `order-service`; (2) write PromQL for 5m req/s and p95 latency; (3) contrast SLI vs SLO vs SLA; (4) explain Counter vs Gauge vs Histogram.
- **Intermediate:** (5) Boot `projects/phase-14-observability` and inspect Prometheus targets & OTel pipeline; (6) trigger `HighErrorBurnRate` alert and confirm Alertmanager deduplication; (7) pivot from a Jaeger trace to Loki log by `trace_id`; (8) tune Loki labels to prevent cardinality explosion.
- **Advanced:** (9) Implement multi-window burn-rate alerts (Google SRE workbook); (10) instrument Phase 02 Spring Boot service with **OpenTelemetry Java Agent** exporting OTLP; (11) wire Prometheus `AnalysisTemplate` into Phase 13 Argo Rollouts Canary; (12) estimate ELK vs Loki 30-day storage cost for 100 GB/day logs.

## 14.5 Interview Preparation (Section I)
1. **Why p95/p99 instead of average latency?** Averages hide tail latency: if 99% take 20ms and 1% take 10s, average looks fine while 1 in 100 checkouts times out!
2. **What causes Prometheus cardinality explosions?** Placing unbounded values (`user_id`, `email`, `request_id`, dynamic paths) in metric labels spawns millions of time series and OOMs RAM.
3. **ELK vs. Loki?** ELK gives full-text inverted-index speed at higher RAM/disk cost; Loki indexes only low-cardinality labels + stores compressed chunks in S3—dramatically cheaper for cloud-native logs.
4. **Why OpenTelemetry instead of vendor SDKs?** Vendor-neutral OTLP instrumentation avoids lock-in—switch backends (Jaeger → Tempo → Datadog → Honeycomb) by changing *only* the OTel Collector exporter config!
5. **Explain error budgets.** If SLO = 99.9%, error budget = 0.1% (~43.8m/mo). When budget is healthy, ship features rapidly; when exhausted, freeze risky launches and invest in reliability!
