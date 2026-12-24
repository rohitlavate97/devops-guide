# Phase 20 (Part 2) — HA, Autoscaling, DR, Incident Ops, SLOs & FinOps

## 20.6 Reliability Engineering & Autoscaling Strategy

A single autoscaler cannot safely govern both stateless Java APIs and VRAM-bound LLM engines. NexusFlow pairs workload-specific signals with strict disruption budgets:

| Workload | Primary Scaling Signal | Scaler / Controller | Min/Max Policy & Gotchas |
| :--- | :--- | :--- | :--- |
| **Spring Boot APIs** | CPU (`65%`) + RPS / p95 latency | HPA + Karpenter (Graviton `c8g`/`m8g`) | Set `MaxRAMPercentage=75.0`, startup probe (`>=45s`), PDB `minAvailable: 66%` |
| **FastAPI AI Orchestrator** | In-flight async requests / event-loop lag | HPA (custom OTel metric) | Never scale Python async services on CPU alone when I/O-bound on LLM calls |
| **Kafka / Temporal Workers** | Consumer lag / pending workflow queue | **KEDA** ScaledObject | Scale to `minReplicaCount: 1` for critical queues; idempotent task retries mandatory |
| **vLLM `v0.35` GPU Pool** | KV-cache % utilization + waiting queue | Custom Prometheus HPA + Karpenter GPU | GPU node cold boot takes minutes: keep **1 warm replica**, avoid aggressive scale-down |
| **PostgreSQL `18` / Qdrant** | Storage IOPS, RAM cache hit ratio, connections | Vertical sizing + read replicas + PgBouncer | Connection pool **before** scaling API pods, or pod spikes exhaust `max_connections` |

**Core High-Availability Invariants:**
- **Zero single-AZ dependencies:** Spread stateless pods across 3 AZs via `topologySpreadConstraints` (`whenUnsatisfiable: DoNotSchedule` for critical tiers).
- **Graceful shutdown:** Configure `preStop` sleep (`5–10s`) + `terminationGracePeriodSeconds` (`>=45s` API, `>=120s` Temporal/streaming LLM workers) so Load Balancers drain connections before `SIGTERM` closes sockets.
- **No cascading retries:** Enforce retry budgets + exponential backoff with jitter (Phase 04) *only* at the edge or idempotent workflow step—never retry blindly across 4 microservice hops (`3^4 = 81x` amplification storm).

---

## 20.7 Disaster Recovery (DR), Backups & Game Days

Backup schedules are fiction until **automated restores succeed inside an isolated environment**. NexusFlow enforces the **3-2-1-1-0 Backup Rule** (Phase 04) with tiered DR objectives:

| Tier | Strategy | Target RPO | Target RTO | Components & Cost Trade-Off |
| :--- | :--- | :---: | :---: | :--- |
| **Tier 0 — Core Auth/Orders** | Warm Standby (Multi-Region) | `< 5 min` | `< 15 min` | RDS cross-region async replica + S3 CRR + pre-sized EKS (`min=2`) — moderate cost |
| **Tier 1 — RAG / Vector / ML** | Pilot Light + S3 Replay | `< 1 hr` | `< 1 hr` | Rebuild Qdrant indexes from immutable S3 corpus + restore MLflow artifacts from Object Lock |
| **Tier 2 — Observability / Dev** | Backup & Restore (IaC) | `< 24 hr` | `< 4 hr` | Terraform `apply` + Velero cluster state + Prometheus remote-write snapshots — lowest cost |

> [!WARNING]
> **Immutable Ransomware Protection:** Store production PostgreSQL base backups, WAL archives, Terraform state versions, and ML model artifacts in **S3 buckets with Versioning + Object Lock (Compliance Mode)** and a separate break-glass AWS backup account—never let a compromised EKS node role delete backups!

**Quarterly DR Game Day Checklist:**
1. Restore last night's encrypted PostgreSQL 18 backup into an isolated VPC; verify row counts, checksums, and `pgvector` index health.
2. Simulate primary AZ blackhole (`network ACL` deny in staging); confirm RDS Multi-AZ failover `< 60s` and pod rescheduling.
3. Re-provision one EKS namespace from scratch purely via **Argo CD `v3.6.7`** + **ESO/OpenBao** to catch hidden manual `kubectl edit` drift.
4. Record *measured* RPO/RTO against targets; publish remediation tickets for any gap `> 10%`.

---

## 20.8 SLO Implementation & Multi-Window Burn-Rate Alerting

Alerting on raw CPU spikes creates alert fatigue; alerting on **SLO error-budget burn rate** pages humans *only* when user experience is genuinely at risk:

| Service / User Journey | SLI Definition | 30-Day SLO Target | Error Budget (Minutes) |
| :--- | :--- | :---: | :---: |
| **Order/Billing REST API** | Good (`2xx/3xx/4xx != 429`, `< 500ms`) / Total | `99.95%` | `21.6 min / 30d` |
| **ML Inference Endpoint** | Non-`5xx` predictions `< 150ms` p95 | `99.9%` | `43.2 min / 30d` |
| **LLM Gateway (Interactive)** | `TTFT < 1.5s` & successful completion | `99.5%` | `216 min / 30d` |
| **Agent Workflows (Async)** | Completed or cleanly `AWAITING_APPROVAL` within SLA | `99.0%` | `432 min / 30d` |

```promql
# Example multi-window, multi-burn-rate alert (Google SRE Workbook pattern)
# Page SEV-1 when 1h AND 5m error rates both exceed 14.4x the 99.95% budget (0.0005)
(
  sum(rate(http_requests_total{service="order-service",status=~"5.."}[1h]))
  /
  sum(rate(http_requests_total{service="order-service"}[1h]))
) > (14.4 * 0.0005)
and
(
  sum(rate(http_requests_total{service="order-service",status=~"5.."}[5m]))
  /
  sum(rate(http_requests_total{service="order-service"}[5m]))
) > (14.4 * 0.0005)
```

**Error-Budget Governance Policy:**
- **Budget remaining `> 25%`:** Normal feature velocity and automated canary promotions.
- **Budget remaining `1%–25%`:** Freeze risky schema/infra migrations; prioritize top-3 reliability debt items.
- **Budget exhausted (`0%`):** Halt non-security feature launches; require VP/Principal sign-off and reliability sprint until rolling budget recovers.

---

## 20.9 Incident Management (SEV-1 to SEV-4) & Postmortems

| Severity | Definition | Response SLA | Comms Cadence | Escalation |
| :--- | :--- | :---: | :--- | :--- |
| **SEV-1** | Total outage, data loss, active breach, or cross-tenant RAG leak | `< 5 min` (24×7 page) | Every `15 min` | Incident Commander + Security + Exec |
| **SEV-2** | Major degradation (SLO burn `> 6x`, LLM gateway down with fallback failing) | `< 15 min` | Every `30 min` | On-call SRE + Service Lead |
| **SEV-3** | Minor feature broken, single non-prod env or batch Airflow DAG delayed | Next business hour | Daily | Owning team channel |
| **SEV-4** | Cosmetic bug, non-urgent doc/alert tuning | Sprint backlog | Weekly | Ticket queue |

**Blameless Postmortem Template (published within 48 hours of SEV-1/2):**
1. **Impact Summary:** Exact UTC window, affected tenants, revenue/SLA impact, error budget consumed.
2. **Timeline:** Timestamped UTC detection → triage → mitigation → recovery events (pulled from Grafana/Loki/Langfuse trace IDs, never memory).
3. **Root Cause & Contributing Factors:** Technical *and* process/guardrail gaps (avoid "human error" as a root cause!).
4. **What Worked Well / Where We Got Lucky:** Preserve positive resilience patterns.
5. **Preventive Action Items:** Owner + due date + verification test (e.g., Kyverno rule, PromQL alert, unit test in CI).

---

## 20.10 Enterprise FinOps & AI Cost Optimization

Cloud bills for modern AI platforms fail in **four predictable places**: idle GPU instances, unconstrained NAT Gateway egress, un-routed frontier LLM token spend, and un-lifecycle'd logs/object storage.

### Reference Monthly Baseline Budget (Illustrative Mid-Scale Production)

> [!NOTE]
> The figures below are **illustrative planning estimates** (us-east-1 list/blended assumptions, NOT live AWS quotes). Always confirm exact current pricing via AWS Pricing Calculator and Cost Explorer/CUR before budgeting.

| Cost Category | Unoptimized Baseline | Optimized NexusFlow Design | Primary Lever | Est. Monthly Savings |
| :--- | ---: | ---: | :--- | ---: |
| **Compute (EKS Apps)** | `$3,200` | `$1,950` | Graviton (`m8g`), Karpenter consolidation, Spot workers | `39%` |
| **Data (RDS PG18 + Redis + S3)** | `$2,100` | `$1,580` | GP3 right-sizing, S3 Intelligent-Tiering & lifecycle expiry | `25%` |
| **Networking (NAT + Egress)** | `$950` | `$320` | **S3 Gateway Endpoint** (free!), VPC interface endpoints selectively | `66%` |
| **GPU Inference (`vLLM`)** | `$6,400` | `$3,840` | FP8 quantization (halves VRAM!), continuous batching, off-peak scale | `40%` |
| **Hosted LLM Tokens** | `$5,800` | `$2,320` | LiteLLM tiered routing (small/local first), semantic cache, prompt caps | `60%` |
| **Observability (Logs/Metrics)** | `$1,550` | `$890` | Loki label discipline, drop high-cardinality pod UID labels, sampling | `43%` |
| **Total Monthly Estimate** | **`$20,000`** | **`$10,900`** | **Full-stack engineering FinOps** | **`~$9,100 / mo (45.5%)`** |

**Non-Negotiable FinOps Guardrails:**
- Tag every cloud resource (`env`, `service`, `team`, `cost-center`, `data-class`) via Terraform `default_tags` (Phase 10).
- Enforce per-tenant **TPM/USD daily budget caps** inside **LiteLLM** (Phase 18) and `max_steps` inside agent orchestrators (Phase 19).
- Set **AWS Budgets anomaly alerts** at `80%`, `100%`, and `120%` forecasted spend with Slack/PagerDuty hooks.
- Review **idle GPUs (`DCGM_FI_DEV_GPU_UTIL < 15%`)**, orphaned EBS volumes, and unused ALB/EIPs weekly.
