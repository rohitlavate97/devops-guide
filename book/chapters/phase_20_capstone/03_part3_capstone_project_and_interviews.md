# Phase 20 (Part 3) — Capstone Project 20, Exercises & Principal Interviews

## 20.11 Project 20: NexusFlow Enterprise AI Platform Capstone

### 1–5. Business Scenario, Problem, Objectives, Functional & Non-Functional Requirements
- **Scenario:** NexusFlow is scaling from a single-team SaaS prototype to a multi-tenant regulated enterprise platform running **billing/order microservices** alongside **fraud ML scoring, internal policy RAG, and autonomous support/ops agents**.
- **Problem:** Siloed pipelines, unverified container images, inconsistent IAM permissions, invisible agent tool loops, unmonitored model drift, and runaway GPU/token spend expose the company to outages, breaches, and margin erosion.
- **Objectives:** Unify Phases 01–19 under one declarative platform blueprint with automated invariant verification, DR/SLO contracts, incident runbooks, and transparent FinOps modeling.
- **Functional Requirements:** Serve REST APIs, ML inference, hybrid RRF RAG with tenant ACLs, and approval-gated durable agent workflows via a single TLS 1.3 gateway; deploy continuously via GitOps with canary rollbacks.
- **Non-Functional Requirements:** `99.95%` core API availability; `< 5 min` Tier-0 RPO / `< 15 min` RTO; zero static cloud keys; zero cross-tenant RAG leakage; full OpenTelemetry + Langfuse trace correlation; reproducible automated offline verification.

### 6–10. Technology Selection, Architecture & Complete Folder Structure
All component selections align with the verified December 2026 baselines in Section 20.1 (`Java 25 / Spring Boot 4.2.1`, `FastAPI 0.168.x`, `PG 18`, `Redis 8.2`, `Kafka 4.2 KRaft`, `Qdrant v1.20.4`, `pgvector v1.0.0`, `MLflow v3.18.2`, `KServe v0.17`, `vLLM v0.35.0`, `LiteLLM`, `LangGraph 1.3.6`, `Spring AI 2.1.1`, `Temporal v1.33.0`, `Langfuse v4`, `Terraform >=1.10`, `AWS Provider ~>6.0`, `EKS 1.37`, `Helm 4`, `Argo CD v3.6.7`, `Prometheus v3.17.0`, `Grafana v13.4.1`, `Loki v3.7.11`, `OTel v0.167.0`, `Trivy v0.77.0`, `Cosign v3.1.7`, `Kyverno v1.20.0`, `Vault v2.2.3`/`OpenBao v2.7.4`).

```text
projects/phase-20-enterprise-capstone/
├── README.md
├── config/
│   └── platform-blueprint.json        # Declarative 7-layer NexusFlow manifest (all 20 phases)
├── runbooks/
│   └── sev1-incident-runbook.md       # 03:00 triage, rollback & postmortem runbook
├── src/
│   └── capstone_verifier.py           # Cross-phase repo, invariant, SLO, DR & FinOps verifier
└── tests/
    └── test_capstone.py               # Automated offline verification suite
```

### 11–16. Installation, Execution, Testing & Validation
Zero external dependencies are required to run the capstone verifier locally (Python 3.12+ standard library):

```bash
# Run full automated capstone verification suite
python -m unittest discover -s projects/phase-20-enterprise-capstone/tests -v

# Print human-readable enterprise readiness, SLO error-budget & FinOps report
python projects/phase-20-enterprise-capstone/src/capstone_verifier.py
```

What `capstone_verifier.py` checks **directly against this repository on disk**:
1. Confirms all **20 companion projects** (`projects/phase-01-*` through `projects/phase-20-*`) exist on disk.
2. Confirms all **7 architecture layers** and mandatory December 2026 standards (no retired `ingress-nginx`, no DynamoDB TF lock, no archived `TorchServe` as active server, `use_lockfile`, PG18, Kafka KRaft, Gateway API, Cosign, Kyverno CEL, Langfuse, Temporal, HITL) are declared in `config/platform-blueprint.json`.
3. Computes exact **30-day SLO error budgets** (minutes) and **burn-rate alert thresholds** (`14.4×` 1h/5m fast page; `6×` 6h/30m ticket).
4. Computes **FinOps delta** (unoptimized vs. optimized monthly total and percentage savings) and checks DR **RPO/RTO** tier compliance (`Tier 0` RPO `<= 5m`, RTO `<= 15m`).

### 17–22. Failure Simulation, Troubleshooting, Security, Performance & Cost Notes
- **Failure Simulation:** Test `capstone_verifier.py` with a mutated blueprint missing `tenant_acl_filter` or using `ingress-nginx` → verifier fails with explicit error list (`test_mutated_blueprint_fails_invariants`).
- **Live Cloud Simulation (AWS staging only — NOT executed offline here):** Run `terraform validate`, `aws iam validate-policy` (Access Analyzer), `helm lint`, `kyverno test`, Trivy image scan, Cosign verify, `k6` load test, and Chaos Mesh pod-kill/AZ-isolation drills before production launch.
- **Security Controls:** Zero static credentials (`OIDC` + `EKS Pod Identity` + `OpenBao/Vault` + `ESO`), `PSS restricted`, Kyverno CEL signature enforcement, IMDSv2, encrypted EBS/RDS/S3 + Object Lock, tenant ACLs before vector scoring, indirect prompt-injection filtering, HITL approval gates.
- **Production Deployment Sequence:**
  1. Provision VPC/IAM/KMS/RDS/S3/EKS via **Terraform `>=1.10`** (`use_lockfile=true`).
  2. Bootstrap **Argo CD `v3.6.7`**, **Kyverno `v1.20.0`**, **OpenBao/Vault + ESO**, **OTel/Prometheus/Grafana/Loki/Langfuse**, **Karpenter**, and **Gateway API**.
  3. Apply Ansible baseline if operating any supporting Linux VMs/bastions.
  4. Merge signed application/AI Helm values into the GitOps repo; Argo Rollouts shifts canary traffic (`5% → 25% → 50% → 100%`) gated on PromQL error-budget metrics.
  5. Execute smoke tests, DR restore verification, and SLO dashboard sign-off.

### 23. Final Deliverables Checklist
- [x] Consolidated master Markdown (`book/master/Modern_DevOps_Software_AI_Engineering_Master.md`) covering Phases 01–20.
- [x] Clickable Table of Contents & Index (`book/master/TOC_AND_INDEX.md`).
- [x] Progressive Glossary (`book/appendices/01_glossary.md`) and Official References (`book/appendices/02_references.md`).
- [x] 20 executable companion project directories (`projects/phase-01-*` through `projects/phase-20-*`).
- [x] **One single consolidated PDF:** `Modern_DevOps_Software_AI_Engineering_Complete_Guide.pdf`.

---

## 20.12 Capstone Hands-On Exercises
1. **Run the Capstone Verifier:** Execute `capstone_verifier.py` and `test_capstone.py`; inspect every SLO error budget and FinOps line item.
2. **Add a New Microservice:** Register a `notification-service` in `config/platform-blueprint.json` with an explicit SLO target, owner, and DR tier; confirm verification stays green.
3. **Simulate a Governance Regression:** Temporarily flip `"enforce_cosign_verify": false` and confirm the verifier blocks readiness.
4. **Live Sandbox Extension:** Spin up a local Kind/k3d cluster, install Gateway API + Prometheus + Argo CD, and deploy the Phase 12/13 manifests to practice a real rollback.
5. **Run a Tabletop SEV-1 Drill:** Walk your team through `projects/phase-20-enterprise-capstone/runbooks/sev1-incident-runbook.md` for a simulated cross-tenant RAG leak or `vLLM` KV-cache OOM outage.

---

## 20.13 Principal-Level System Design & Interview Q&A

1. **Design an end-to-end delivery pipeline for both Spring Boot microservices and LLM/agent services without duplicating security controls.**  
   Use shared reusable workflows (OIDC STS, Trivy, CycloneDX SBOM, Cosign keyless signing), converging on GitOps (`Argo CD v3.6.7`) and cluster-level **Kyverno `v1.20.0`** CEL verification. Divergence occurs strictly at the validation layer: Java runs JUnit 6 + Testcontainers + JaCoCo; ML runs DVC/MLflow F1 promotion gates; RAG/agents run recall, faithfulness, and indirect prompt-injection red-team evals before promoting Git tags.

2. **How do you prevent a bad agent deployment from burning `$50,000` overnight or deleting customer data?**  
   Defense in depth across 4 layers: (1) **LiteLLM** per-tenant/per-service hard TPM and daily USD budget caps; (2) agent orchestrator `max_steps` + wall-clock timeouts; (3) least-privilege tool separation + **HITL approval gates** (`Temporal v1.33` durable pauses) on destructive writes; (4) **Langfuse `v4`** + Prometheus cost-burn-rate alerts triggering circuit-breaker kill switches.

3. **Why did Kubernetes teams migrate away from `ingress-nginx` and Terraform teams away from DynamoDB state locking?**  
   `kubernetes/ingress-nginx` was **retired in March 2026**, making **Gateway API** (`Gateway`/`HTTPRoute`) the standard for expressive, multi-team, role-oriented routing (canary weights, headers, gRPC, TLS). Terraform `>=1.10` / OpenTofu added native S3 conditional-write locking (`use_lockfile = true`), eliminating DynamoDB table sprawl, IAM surface, and extra cost.

4. **Your p99 latency on the AI assistant jumped from `1.2s` to `14s`, yet CPU is `28%`. Walk through your triage.**  
   Use OpenTelemetry + Langfuse trace spans (`traceparent`) to isolate the slow child span: check (a) **Qdrant/pgvector** filtered search time (missing HNSW/payload index?); (b) **`vLLM` waiting queue & KV-cache saturation** (GPU VRAM pressure causes preemption spikes even when host CPU sits idle); (c) **TTFT vs TPOT** split (long RAG prompts inflate prefill TTFT); (d) external **LiteLLM** upstream `429` retries / backoff amplification.

5. **How do you achieve `RPO < 5 min` and `RTO < 15 min` for an enterprise AI SaaS without paying `2x` full idle GPU cost?**  
   Keep **Tier-0 transactional state** (RDS PG18 cross-region replica, S3 CRR, minimal EKS API nodes) in warm standby while relying on **re-creatable/routed AI capacity**: fail over LLM inference temporarily to a hosted API fallback via **LiteLLM** during regional GPU re-provisioning, and rebuild stateless Qdrant indexes from immutable Object-Lock S3 snapshots while keeping the core order/billing path unaffected.

6. **How do classical ML drift monitoring and LLM/agent observability complement each other?**  
   Classical ML monitors statistical input/prediction shift (**PSI/KS**) and delayed label accuracy (Phase 17). LLMs/agents rarely have simple numeric labels, so **Langfuse `v4`** pairs trace-level operational metrics (`TTFT`, `TPOT`, tokens, USD, tool failure rate) with continuous **automated evaluators** (hallucination/faithfulness, citation accuracy, guardrail trigger rate, user thumbs-down) and periodic human review.

7. **Explain why `tenant_id` filtering must happen inside the vector DB query rather than after LLM generation or prompt assembly.**  
   Post-filtering wastes top-K recall, leaks unauthorized documents into the LLM context window (risking extraction via prompt injection), and violates SOC 2/GDPR data-boundary isolation. Filtering *at retrieval time* guarantees unauthorized vectors never leave storage.

8. **What distinguishes a mature SRE error-budget policy from a vanity uptime dashboard?**  
   A dashboard is passive; an **error-budget policy** ties objective burn-rate alerts (`14.4×` fast burn / `6×` slow burn) directly to **change-management decisions**—pausing non-security launches and shifting engineering capacity to reliability debt when burn accelerates.

9. **How do you cut an AWS + AI bill by `35–50%` without harming reliability?**  
   Eliminate pure waste first: **S3 Gateway Endpoints** (remove NAT per-GB fees), right-sized Graviton + Karpenter Spot for fault-tolerant workers, **FP8 quantization + continuous batching** on `vLLM`, **LiteLLM tiered routing** (send simple queries to small/local models + semantic cache), Loki label cardinality pruning, and S3 Intelligent-Tiering/lifecycle expiry.

10. **You inherited a 5-year-old Jenkins + EC2 fleet and must modernize to EKS + GitOps + AI safely. What is your 90-day phased roadmap?**  
    *Days 1–30:* Establish baselines, observability (OTel/Prometheus/Loki), SBOM/Trivy visibility, Terraform remote state (`use_lockfile`), and stop secret sprawl (Vault/OpenBao + Push Protection).  
    *Days 31–60:* Containerize top 2 services (multi-stage non-root), stand up EKS `1.37` + Gateway API + Argo CD `v3.6` + Kyverno `v1.20` (`Audit` mode first), migrate CI secrets to OIDC.  
    *Days 61–90:* Switch Kyverno to `Enforce` on new workloads, enable Argo Rollouts canary + SLO alerts, onboard FastAPI/RAG/LLM gateway with hard budget caps, and run the first DR restore game day.
