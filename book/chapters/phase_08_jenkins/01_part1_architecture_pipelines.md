# Phase 08 — Jenkins and Enterprise CI/CD Engineering

> **Verified Phase 08 Baseline (December 2026):**  
> **Jenkins LTS:** **`2.580.3`** (Nov 25, 2026) — **requires OpenJDK 21 or OpenJDK 25** (Java 17 reached EOL on Jenkins LTS after `2.541.x` under Jenkins' 2+2+2 Java support policy).  
> **Ecosystem:** **JCasC** (Configuration as Code), **Kubernetes Plugin** (ephemeral pod agents), **Shared Libraries** (`vars/*.groovy`), **Trivy** `v0.77.0`  
> **Companion Project:** `projects/phase-08-jenkins-enterprise/` — *Enterprise Jenkins Pipeline for Spring Boot Microservices*

---

## 8.1 Fundamentals & Enterprise Architecture: Controller and Distributed Agents

### A. Why Jenkins Still Exists in Large Enterprises

Despite **GitHub Actions** dominating greenfield cloud-native teams (Phase 07), **Jenkins** remains entrenched across banks, telecoms, defense contractors, and large Java enterprises running on-premises or private-VPC SCM servers, custom compliance gates, legacy Maven monoliths, and decade-old shared libraries. Understanding Jenkins internals lets you operate, harden, and—where justified—migrate enterprise CI/CD safely without disrupting hundreds of developers.

### B. Internal Architecture: Controller, Queue, Executors & Remoting

Jenkins separates **orchestration state** from **untrusted build execution**:

1. **Controller (formerly "master"):** Runs inside a single JVM process (OpenJDK 21/25), hosts the web UI, REST API, webhook listener (`/github-webhook/`), build scheduler, RBAC authorization engine, encrypted secret store (`credentials.xml` encrypted by `secrets/master.key` and `hudson.util.Secret`), and XML job configuration under `JENKINS_HOME`.
2. **Distributed Agents (formerly "slaves"):** Isolated VMs, containers, or ephemeral Kubernetes pods communicating via **inbound WebSocket** (preferred behind NAT/firewalls — no exposed inbound TCP `50000` port required!) or outbound SSH (`agent-jar`).
3. **CPS Execution Engine (Pipeline Continuation-Passing Style):** Declarative and Scripted `Jenkinsfile`s execute Groovy transformed via CPS so pipeline state serializes to disk (`program.dat`) across controller restarts—which also means non-serializable Java objects inside Groovy loops throw `NotSerializableException` unless marked `@NonCPS`.

```mermaid
flowchart TB
    GH["GitHub / GitLab Webhook (HMAC-SHA256 Verified)"] --> CTL["Jenkins 2.580.3 Controller (numExecutors: 0, JCasC, JDK 21/25)"]
    CTL -- "Kubernetes Plugin (ephemeral pod per build)" --> A1["Pod Agent: maven (JDK 21/25 + cached .m2)"]
    CTL -- "Sidecar Container" --> A2["Pod Agent: trivy / rootless BuildKit"]
    CTL -- "Scoped Lookup Only" --> VLT["Vault / OpenBao / Credentials Store"]
    A1 --> ART["Artifact Registry (Nexus / Artifactory / ECR)"]
    A2 --> ART
    CTL --> OBS["Prometheus /metrics + Audit Logs"]
```

> [!WARNING]
> **Enterprise Rule #1 — Set `numExecutors: 0` on the Controller:** Never run application builds on the Jenkins controller. Any untrusted `sh` step or compromised Maven plugin executing on the controller can read `$JENKINS_HOME/secrets/master.key` and decrypt **every** production credential across the entire organization.

### C. Installation & Immutable Controller Setup (JCasC)

Manual click-ops configuration causes undocumented snowflake controllers that take days to rebuild after a disk failure. Production teams run a **pinned container image** with **baked plugins (`plugins.txt`)** and **JCasC (`casc/jenkins.yaml`)**:

- **Controller image:** `jenkins/jenkins:2.580.3-lts-jdk21` (or `-jdk25` after validating plugin compatibility).
- **Plugin pinning:** Install plugins via `jenkins-plugin-cli --plugin-file plugins.txt` at image build time rather than clicking "Update All" in production.
- **Persistent storage:** Mount `$JENKINS_HOME` onto encrypted backed-up storage (EBS `gp3` or EFS only for low-IOPS metadata — **never** run busy workspace builds on NFS/EFS!).
- **No `pollSCM`:** Always push events via HMAC-verified webhooks (`/github-webhook/`). Cron polling wastes controller threads and delays feedback.

## 8.2 Declarative vs. Scripted Pipelines & Core Engineering

| Dimension | **Declarative Pipeline** (`pipeline { ... }`) | **Scripted Pipeline** (`node { ... }`) |
| :--- | :--- | :--- |
| **Syntax & Validation** | Strict schema (`agent`, `options`, `stages`, `post`, `when`); pre-validated before execution | Arbitrary Groovy (`try/catch/finally`, custom loops, closures) |
| **Blue Ocean / Stage View** | Clean structured stage graph and `post` conditions | Free-form stages; harder to standardize across 50 repos |
| **Error Handling & Retries** | Declarative `retry(3)`, `timeout(...)`, `post { always/failure/cleanup }` | Full programmatic control |
| **Recommended Enterprise Role** | **90%+ of application `Jenkinsfile`s** | Internal reusable steps inside **`vars/*.groovy`** Shared Libraries |

### Essential Declarative Guardrails

1. **`options { disableConcurrentBuilds(); timeout(time: 30, unit: 'MINUTES'); timestamps() }`** — prevents wedged builds from tying up agents indefinitely and caps log retention (`buildDiscarder(logRotator(numToKeepStr: '30', artifactNumToKeepStr: '10'))`).
2. **`parallel { ... }`:** Execute independent verification checks (**SonarQube**, **Trivy FS**, **Checkov**, **OWASP**) concurrently inside one pod agent with multi-container sidecars (`container('trivy')`). Add `failFast true` when fast developer feedback outweighs collecting all reports.
3. **Artifacts vs. External Registries:** Use `junit` for test XML trend charts and `archiveArtifacts` **only** for lightweight metadata/reports (`jacoco/**`). Push release JARs and container images to **Nexus/Artifactory/ECR**—storing gigabytes of JARs inside `$JENKINS_HOME` exhausts controller disk and slows backups!
4. **Freestyle Jobs:** Avoid XML Freestyle jobs completely; they lack PR review, branch history, rollback, and drift visibility.
