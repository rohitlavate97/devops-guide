# Complete 20-Phase Learning Roadmap

## The Evolving Reference Platform: NexusFlow

Rather than presenting 20 disconnected tutorials, this book builds one realistic enterprise platform—**NexusFlow** (an order, billing, knowledge, and AI operations SaaS)—across all 20 phases. Each phase solves a concrete scaling, delivery, security, or AI-operations bottleneck introduced by the previous phase.

```mermaid
flowchart LR
    subgraph F["Stage 1: Foundations (Phases 01-05)"]
        P01["P01: Linux & OS"] --> P02["P02: Networking & Nginx"]
        P02 --> P03["P03: Git & GitHub"]
        P03 --> P04["P04: Bash & Python Auto"]
        P04 --> P05["P05: Ansible Config Mgmt"]
    end

    subgraph C["Stage 2: CI/CD & Containers (Phases 06-09)"]
        P06["P06: Maven/Gradle & Tests"] --> P07["P07: GitHub Actions Deep Dive"]
        P07 --> P08["P08: Enterprise Jenkins"]
        P08 --> P09["P09: Docker & Compose"]
    end

    subgraph I["Stage 3: Cloud, K8s & GitOps (Phases 10-13)"]
        P10["P10: Terraform IaC"] --> P11["P11: AWS Cloud Arch"]
        P11 --> P12["P12: Kubernetes & EKS"]
        P12 --> P13["P13: GitOps & Argo CD"]
    end

    subgraph O["Stage 4: Reliability & Security (Phases 14-15)"]
        P14["P14: Observability & SLOs"] --> P15["P15: DevSecOps & Supply Chain"]
    end

    subgraph A["Stage 5: MLOps, LLMOps & AgentOps (Phases 16-20)"]
        P16["P16: MLOps Training"] --> P17["P17: ML Serving & Drift"]
        P17 --> P18["P18: LLMOps & vLLM"]
        P18 --> P19["P19: RAG & AI Agents"]
        P19 --> P20["P20: Enterprise Capstone"]
    end

    P05 --> P06
    P09 --> P10
    P13 --> P14
    P15 --> P16
```

## Phase-by-Phase Progression Matrix

| Phase | Title | Core Focus | Progressive NexusFlow Deliverable | Status |
| :--- | :--- | :--- | :--- | :--- |
| **01** | Linux Administration & OS Fundamentals | Kernel, FHS, permissions, processes, EEVDF, cgroups v2, LVM, `systemd`, OpenSSH 10.x/9.6, logs, cron/timers, Bash 5.3 | Hardened single Linux compute node + **NexusOps Admin & Automation Toolkit** | **Completed** |
| **02** | Computer Networking for Software & AI Engineers | OSI/TCP-IP, CIDR, DNS, TLS, NAT, firewalls, proxies, `tcpdump` | Nginx TLS reverse proxy & LB fronting multiple Spring Boot services | **Completed** |
| **03** | Git, GitHub & Professional Workflows | Internals, branching, trunk-based vs GitFlow, PRs, hooks, SemVer | Team GitHub governance, branch protection, and release workflow | **Completed** |
| **04** | Bash, Python & Infrastructure Automation | Robust scripting, APIs, JSON/YAML, backups, health checks | Automated server maintenance & backup toolkit (Bash + Python) | **Completed** |
| **05** | Ansible & Configuration Management | Agentless SSH automation, roles, Jinja2, Vault, dynamic inventory, Molecule | Multi-node Linux fleet provisioning matching Phase 01–02 baseline | **Completed** |
| **06** | Build Automation & Application Testing | Maven/Gradle, JUnit/TestNG, integration/API tests, SonarQube, SCA | Spring Boot 4.2 multi-module CI build & quality gate system | **Completed** |
| **07** | GitHub Actions — Complete CI/CD Engineering | Deep dive: triggers, matrices, reusable workflows, Docker, OIDC/AWS, K8s, security, vs Jenkins | 8 CI/CD pipelines spanning Java, Python, Frontend, AI, Docker, AWS, K8s, Terraform | **Completed** |
| **08** | Jenkins & Enterprise CI/CD Engineering | Controller/agents, declarative/scripted pipelines, shared libraries, K8s agents | Enterprise Jenkins pipeline for Spring Boot microservices | **Completed** |
| **09** | Docker & Container Engineering | Layers, multi-stage, BuildKit, networking, volumes, Compose, scanning | Containerized Spring Boot + PostgreSQL + Redis + Kafka + Nginx stack | **Completed** |
| **10** | Terraform & Infrastructure as Code | Modules, remote state/locking, workspaces, drift, testing, CI/CD | Reusable AWS Terraform module suite with remote state & policy checks | **Completed** |
| **11** | AWS Cloud Engineering | IAM, VPC, ALB/NLB, ASG, RDS, Route 53, ECR/ECS/EKS, Lambda, KMS, FinOps | Highly available full-stack NexusFlow deployment on AWS | **Completed** |
| **12** | Kubernetes & Advanced Orchestration | Control plane, pods/deployments, StatefulSets, HPA/VPA, Helm, RBAC, NetworkPolicies, EKS | Production Spring Boot microservices running on Amazon EKS | **Completed** |
| **13** | GitOps & Modern Deployment Engineering | Desired state, Argo CD, Kustomize/Helm, progressive delivery, rollbacks | GitHub + Argo CD multi-environment Kubernetes delivery loop | **Completed** |
| **14** | Monitoring, Logging & Observability | Prometheus/PromQL, Grafana, Alertmanager, ELK, Loki, OTel, Jaeger, SLIs/SLOs | Unified metrics, logs, tracing, and SLO alerting platform | **Completed** |
| **15** | DevSecOps & Supply Chain Security | SAST/DAST/SCA, Trivy, Checkov, Vault, SBOM, Cosign, Policy as Code | Hardened end-to-end DevSecOps pipeline & runtime security gates | **Completed** |
| **16** | MLOps Fundamentals & ML Infrastructure | DVC, MLflow, feature engineering, Airflow/Kubeflow, PyTorch/Scikit-learn | Automated ML training & experiment tracking pipeline (fraud/churn) | **Completed** |
| **17** | ML Model Serving, Inference & Monitoring | FastAPI, BentoML, KServe, TorchServe, GPU serving, drift, Evidently AI | Production ML inference API with drift detection & retraining hooks | **Completed** |
| **18** | LLMOps & Generative AI Infrastructure | Ollama, Hugging Face, vLLM, quantization, KV cache, routing, rate limits, FinOps | Scalable multi-model LLM gateway with GPU monitoring & token cost tracking | **Completed** |
| **19** | RAG Systems, AI Agents & AgentOps | Qdrant/pgvector, hybrid search, reranking, LangGraph, Spring AI, Temporal, Langfuse | Production multi-agent RAG platform with tracing, guardrails & prompt-injection defense | **Completed** |
| **20** | Enterprise Production Engineering Capstone | HA, DR, backups, incident ops, SLOs, FinOps across full software + AI stack | Complete **NexusFlow Enterprise AI Engineering Platform** | **Completed** |

## Dependency Continuity Rule

Every project inherits invariants established in earlier phases:
- **Linux baseline (Phase 01)** — non-root service accounts, least-privilege `sudoers`, hardened OpenSSH, `systemd` sandboxing, persistent `journald`, and automated health probes — reappears inside **Ansible roles (Phase 05)**, **EC2 AMIs (Phase 11)**, **container user IDs & read-only filesystems (Phase 09)**, and **Kubernetes `securityContext` + Pod Security Standards (Phase 12 & 15)**.
- **Exit-code contracts and structured JSON health outputs (Phase 01)** evolve into **Prometheus exporters and readiness probes (Phases 12 & 14)** and **agent/LLM telemetry (Phases 18–19)**.
