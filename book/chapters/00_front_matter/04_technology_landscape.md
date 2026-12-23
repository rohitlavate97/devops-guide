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
