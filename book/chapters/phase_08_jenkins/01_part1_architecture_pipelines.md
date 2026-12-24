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
