# Phase 20 — Enterprise Production Engineering and Final Capstone

> **Verified Phase 20 Capstone Baseline (December 2026 — All 20 Phases Consolidated):**  
> **Application:** Java `25 LTS` + Spring Boot `4.2.1` | Python `3.14`/`3.13` + FastAPI `0.168.x` | React/Angular | Kubernetes Gateway API  
> **Data & Messaging:** PostgreSQL `18` | Redis `8.2` / Valkey | Apache Kafka `4.2.0` (KRaft) | Amazon S3 | Qdrant `v1.20.4` & `pgvector v1.0.0`  
> **AI & AgentOps:** MLflow `v3.18.2` | Airflow `v3.4.1` | KServe `v0.17` | `vLLM v0.35.0` | LiteLLM `v1.108.35 LTS` | Spring AI `2.1.1` | LangGraph `1.3.6` | Temporal `v1.33.0` | Langfuse `v4`  
> **DevOps & Platform:** Git `2.98` | GitHub Actions (`checkout@v7`) | Jenkins `2.580.3` | Maven `3.9.16`/`3.10.3` | Docker `v29+` | Terraform `>=1.10` (AWS Provider `~>6.0`) | Ansible `2.22` | EKS `1.37` / K8s `v1.38` | Helm `4` | Argo CD `v3.6.7`  
> **Observability & Security:** Prometheus `v3.17.0` | Grafana `v13.4.1` | Loki `v3.7.11` | OpenSearch/ELK | OTel `v0.167.0` | Vault `v2.2.3` / OpenBao `v2.7.4` | Trivy `v0.77.0` | Cosign `v3.1.7` | Kyverno `v1.20.0`  
> **Capstone Project:** `projects/phase-20-enterprise-capstone/`

---

## 20.1 Unifying All 7 Layers: The NexusFlow Enterprise AI Platform

Phases 01–19 built every layer of a modern enterprise software and AI organization independently. **Phase 20** integrates them into a single coherent production platform—**NexusFlow**—capable of building, deploying, securing, scaling, observing, and operating **conventional microservices, classical ML models, LLM gateways, hybrid RAG pipelines, and durable multi-agent workflows** under one shared set of SRE, security, and FinOps contracts.

```mermaid
flowchart TB
    USR["External Users & Enterprise API Clients"] --> EDGE["Route 53 + AWS WAF + CloudFront / ALB"]
    EDGE --> GW["Kubernetes Gateway API (Envoy / HTTPRoute, TLS 1.3)"]

    subgraph APP["Application Layer (EKS 1.37 / Helm 4 / PSS Restricted)"]
        UI["React / Angular Web UI"]
        SB["Java 25 / Spring Boot 4.2.1 Microservices (Order, Billing, Auth)"]
        AIAPI["Python / FastAPI 0.168.x AI Orchestrator"]
        AG["Agent Workers (LangGraph 1.3.6 / Spring AI 2.1.1 / Temporal 1.33.0)"]
    end

    GW --> UI
    GW --> SB
    GW --> AIAPI
    AIAPI --> AG

    subgraph DATA["Data & Event Layer (Multi-AZ Encrypted)"]
        PG[("PostgreSQL 18 Multi-AZ + pgvector 1.0")]
        RD[("Redis 8.2 / Valkey Cluster")]
        KF["Apache Kafka 4.2.0 KRaft"]
        QD[("Qdrant v1.20.4 Vector DB")]
        S3[("Amazon S3 (Artifacts, DVC, Models, Backups)")]
    end

    SB --> PG
    SB --> RD
    SB --> KF
    AIAPI --> RD
    AG --> QD
    AG --> PG
    KF --> AG

    subgraph AI["AI, ML & LLM Layer (GPU Node Pools via Karpenter)"]
        MLR["MLflow v3.18.2 Registry (@champion) + Airflow v3.4.1"]
        MLS["ML Inference Service (KServe v0.17 / FastAPI + Drift PSI)"]
        LGW["LiteLLM v1.108.35 LTS Gateway (TPM, Routing, Cost Caps)"]
        VLLM["vLLM v0.35.0 (PagedAttention, FP8, Continuous Batching)"]
    end

    AIAPI --> MLS
    AIAPI --> LGW
    AG --> LGW
    LGW --> VLLM
    MLR --> MLS
    MLR --> S3

    subgraph OBS["Observability Layer"]
        OTEL["OTel Collector v0.167.0"]
        PROM["Prometheus v3.17.0 + Alertmanager"]
        LOKI["Loki v3.7.11 / OpenSearch (ELK)"]
        GRAF["Grafana v13.4.1 (SLO & FinOps Dashboards)"]
        LF["Langfuse v4 (Agent/RAG Traces & Evals)"]
    end

    APP -. "OTLP" .-> OTEL
    AI -. "OTLP /metrics" .-> OTEL
    OTEL --> PROM
    OTEL --> LOKI
    OTEL --> LF
    PROM --> GRAF
    LOKI --> GRAF

    subgraph SEC["Security & Policy Layer"]
        VB["Vault v2.2.3 / OpenBao v2.7.4 + ESO"]
        KYV["Kyverno v1.20.0 CEL ValidatingPolicy"]
        IAM["AWS IAM + EKS Pod Identity + KMS"]
    end

    SEC -. "Enforce & Inject" .-> APP
    SEC -. "Enforce & Inject" .-> AI
```

### Component Responsibilities & Communication Contracts

| Layer | Core Components | Key Protocol / Contract | Primary Source Phases |
| :--- | :--- | :--- | :--- |
| **OS & Edge** | Ubuntu `26.04`/`24.04` LTS, Nginx `1.30`, TLS `1.3` (`OpenSSL 3.5`), AWS WAF/ALB | HTTPS/TLS 1.3, HTTP/2/3, SSE (`proxy_buffering off`) | P01, P02, P05, P11 |
| **Application** | React/Angular UI, Spring Boot `4.2.1` (Java `25`), FastAPI `0.168.x` | REST/JSON, OpenAPI, W3C `traceparent` headers | P02, P06, P09, P12 |
| **Data & Events** | PostgreSQL `18`, Redis `8.2`/Valkey, Kafka `4.2` KRaft, S3, Qdrant `v1.20` / `pgvector 1.0` | TLS JDBC/SQL, RESP3, Kafka binary, S3 Gateway Endpoint, gRPC | P09, P11, P16, P19 |
| **AI Platform** | Airflow `v3.4`, MLflow `v3.18`, KServe `v0.17`, `vLLM v0.35`, LiteLLM, LangGraph/Spring AI, Temporal `v1.33` | OpenAI-compatible HTTP/SSE, `@champion` alias, RRF ACL filter, HITL gate | P16, P17, P18, P19 |
| **Delivery & IaC** | Git `2.98`, GitHub Actions (`checkout@v7`), Jenkins `2.580`, Maven, Docker `v29`, Terraform `>=1.10`, Helm `4`, Argo CD `v3.6` | OIDC keyless STS, SLSA/Cosign attestations, S3 `.tflock`, pull-based GitOps | P03, P04, P06–P10, P12–P13 |
| **Observability** | OTel `v0.167`, Prometheus `v3.17`, Grafana `v13.4`, Loki `v3.7`, ELK/OpenSearch, Langfuse `v4` | OTLP/gRPC, PromQL, structured JSON logs, trace correlation | P14, P17, P18, P19 |
| **Security** | IAM, EKS Pod Identity, KMS, Vault `v2.2`/OpenBao `v2.7`, ESO, Trivy `v0.77`, Cosign `v3.1`, Kyverno `v1.20` | Zero static keys, signed SBOMs, CEL admission deny, tenant ACLs | P01, P07, P11, P12, P15, P19 |

> [!NOTE]
> **Loki vs. ELK (OpenSearch) in Production:** NexusFlow defaults to **Loki `v3.7.11`** for cost-efficient label-indexed Kubernetes log retention, while enterprise compliance teams needing full-text arbitrary regex analytics, long-term SIEM correlation, or legacy Lucene queries add **OpenSearch / ELK** fed from the same **OTel Collector `v0.167.0`** pipeline—avoiding dual logging agents on application nodes.

---

## 20.2 End-to-End Request, RAG, ML, and Agent Sequence Flow

Understanding how a single user request traverses **every** layer simultaneously is essential for diagnosing latency, cost, and partial failures at 03:00.

```mermaid
sequenceDiagram
    autonumber
    actor User
    participant GW as "Gateway API (TLS 1.3)"
    participant SB as "Spring Boot Order/API"
    participant AI as "FastAPI AI Orchestrator"
    participant GRD as "Input Guardrail"
    participant VDB as "Qdrant v1.20 / pgvector"
    participant LLM as "LiteLLM -> vLLM v0.35"
    participant TMP as "Temporal v1.33 Worker"
    participant OTL as "OTel -> Prom + Langfuse v4"

    User->>GW: "POST /api/v1/assistant/resolve (JWT, tenant_id)"
    GW->>SB: "Forward + W3C traceparent"
    SB->>SB: "Validate JWT, rate limit, fetch order state (PG18/Redis)"
    SB->>AI: "Invoke resolve request + tenant ACL claims"
    AI->>GRD: "Screen prompt injection & PII"
    alt "Prompt Injection Detected"
        GRD-->>AI: "BLOCKED (400)"
        AI->>OTL: "Emit blocked span + security metric"
        AI-->>User: "Safe refusal message"
    else "Safe Request"
        AI->>VDB: "Hybrid BM25+Dense RRF query (filtered by tenant_id)"
        VDB-->>AI: "Top-5 safe reranked chunks"
        AI->>LLM: "Chat completion (model route + TPM check + budget cap)"
        LLM-->>AI: "Grounded response + citations + token usage"
        opt "High-Risk Tool Action (refund / prod_deploy)"
            AI->>TMP: "Start durable workflow (HITL pause)"
            TMP-->>AI: "AWAITING_APPROVAL ticket"
        end
        AI->>OTL: "Export spans, TTFT/TPOT, USD cost, PSI & SLO metrics"
        AI-->>SB: "Structured JSON + trace_id"
        SB-->>User: "200 OK (answer, citations, workflow_id)"
    end
```

---

## 20.3 Zero-Trust Software & AI Supply-Chain Delivery Loop

```mermaid
flowchart LR
    DEV["Developer PR (Git 2.98 + Rulesets + Push Protection)"] --> CI["GitHub Actions (checkout@v7) / Jenkins 2.580"]
    CI --> TEST["Unit + Integration + Testcontainers + ML/RAG Evals"]
    TEST --> SEC["SAST (CodeQL) + SCA/Image (Trivy v0.77) + Checkov"]
    SEC --> ART["BuildKit Multi-Stage + SBOM (CycloneDX) + Cosign v3.1"]
    ART --> REG["Amazon ECR + MLflow v3.18 (@challenger -> @champion)"]
    REG --> GITOPS["Git Config Repo PR (Helm 4 / Kustomize Values)"]
    GITOPS --> ARGO["Argo CD v3.6.7 (--server-side Sync)"]
    ARGO --> KYV["Kyverno v1.20 CEL Admission (Verify Signature + PSS)"]
    KYV --> ROLL["Argo Rollouts Canary (PromQL SLO Metric Gate)"]
    ROLL -- "Burn Rate Spike" --> RB["Automated Instant Rollback"]
    ROLL -- "SLO Healthy" --> PROD["Production EKS 1.37 Fleet"]
```

**Why this separation holds under enterprise audits:**
- **CI never holds broad cluster-admin kubeconfigs** (Phase 07/13): CI builds, signs, and proposes a Git commit; **Argo CD `v3.6.7`** pulls verified manifests inside the cluster.
- **Immutable provenance:** Every container carries a **CycloneDX/SPDX SBOM** and **Cosign `v3.1.7`** signature verified at admission time by **Kyverno `v1.20.0`** before a pod can schedule.
- **Dual-pipeline parity:** Organizations migrating gradually from **Jenkins `2.580.3`** keep legacy Spring Boot monoliths on JCasC/Shared Libraries while onboarding AI services and Terraform stacks onto **GitHub Actions** OIDC pipelines—both converging on identical ECR, Trivy, Cosign, and Argo CD gates.

---

## 20.4 Multi-AZ High Availability & Cross-Region DR Topology

```mermaid
flowchart LR
    DNS["Route 53 Health Checks & Failover Routing"] --> PR["Primary Region (e.g., us-east-1)"]
    DNS -. "DR Failover" .-> DR["Secondary Region (e.g., us-west-2)"]

    subgraph PR["Primary Region (3 Availability Zones)"]
        ALB1["ALB / Gateway API"]
        EKS1["EKS 1.37 (AZ-a / AZ-b / AZ-c, Karpenter Spot+OD+GPU)"]
        RDS1[("RDS PostgreSQL 18 Multi-AZ")]
        KAF1["Kafka 4.2 KRaft (3 Brokers, RF=3, min.insync=2)"]
        S3_1[("S3 Versioned + Object Lock")]
    end

    subgraph DR["Warm-Standby DR Region"]
        EKS2["EKS 1.37 (Terraform IaC, Min Nodes)"]
        RDS2[("RDS Read Replica (Async Cross-Region)")]
        S3_2[("S3 CRR Bucket")]
    end

    ALB1 --> EKS1
    EKS1 --> RDS1
    EKS1 --> KAF1
    EKS1 --> S3_1
    RDS1 -. "Async Replication" .-> RDS2
    S3_1 -. "Cross-Region Replication" .-> S3_2
    EKS2 -. "Argo CD Same Git SHA" .-> EKS2
```

---

## 20.5 Master Traceability Matrix Across All 20 Phases

| Phase | Domain | Key Deliverable / Companion Project | Capstone Layer Integrated |
| :---: | :--- | :--- | :--- |
| **01** | Linux & OS | `projects/phase-01-linux-admin-toolkit/` | Hardened compute nodes, non-root UIDs, PSI, exit-code contract |
| **02** | Networking & Nginx | `projects/phase-02-nginx-reverse-proxy/` | TLS 1.3, HTTP/2/3, SSE streaming, upstream keepalive, `nftables` |
| **03** | Git & GitHub | `projects/phase-03-github-team-workflow/` | Rulesets, Push Protection, Conventional Commits, SemVer |
| **04** | Bash & Python Auto | `projects/phase-04-automation-toolkit/` | Atomic writes, `flock`, retry/jitter, tar-slip safety, 3-2-1-1-0 backups |
| **05** | Ansible | `projects/phase-05-ansible-fleet/` | Fleet baseline roles, Vault, dynamic EC2 inventory, Molecule |
| **06** | Build & Testing | `projects/phase-06-spring-build-testing/` | Maven/Gradle, JUnit `6.1.3`, JaCoCo `0.8.16`, Testcontainers, SonarQube |
| **07** | GitHub Actions | `projects/phase-07-github-actions/` | 8 CI/CD workflows, OIDC STS, SHA pinning, `checkout@v7` |
| **08** | Jenkins | `projects/phase-08-jenkins-enterprise/` | JCasC, Shared Libraries, ephemeral K8s build agents |
| **09** | Docker & Compose | `projects/phase-09-docker-stack/` | Multi-stage non-root images, BuildKit, PG18, Redis 8, Kafka 4.2 KRaft |
| **10** | Terraform IaC | `projects/phase-10-terraform-aws/` | S3 `use_lockfile=true`, AWS Provider `~>6.0`, reusable modules |
| **11** | AWS Cloud | `projects/phase-11-aws-ha-fullstack/` | VPC, S3 Gateway Endpoint, IMDSv2, IAM least-privilege, RDS Multi-AZ |
| **12** | Kubernetes & EKS | `projects/phase-12-kubernetes-eks/` | EKS `1.37`, Helm `4`, Gateway API, Karpenter, PSS `restricted` |
| **13** | GitOps & Argo CD | `projects/phase-13-gitops-argocd/` | Argo CD `v3.6.7`, `ApplicationSet`, Argo Rollouts canary |
| **14** | Observability & SRE | `projects/phase-14-observability/` | Prometheus `v3.17`, Grafana `v13.4`, Loki `v3.7`, OTel `v0.167`, SLOs |
| **15** | DevSecOps | `projects/phase-15-devsecops/` | Trivy `v0.77`, Cosign `v3.1`, Kyverno `v1.20` CEL, Vault/OpenBao + ESO |
| **16** | MLOps Training | `projects/phase-16-mlops-training/` | DVC `v3.67`, MLflow `v3.18`, Airflow `v3.4`, promotion F1 gate |
| **17** | ML Model Serving | `projects/phase-17-ml-serving/` | FastAPI serving, KServe `v0.17`, PSI drift monitor & retrain trigger |
| **18** | LLMOps | `projects/phase-18-llmops-gateway/` | `vLLM v0.35`, LiteLLM, VRAM sizing, TPM limits, model routing, USD tracking |
| **19** | RAG & AI Agents | `projects/phase-19-rag-agents/` | Qdrant `v1.20`/`pgvector 1.0`, hybrid RRF, injection guard, HITL, Langfuse `v4` |
| **20** | Enterprise Capstone | `projects/phase-20-enterprise-capstone/` | Unified blueprint, automated cross-phase verifier, DR/SLO/FinOps model |
