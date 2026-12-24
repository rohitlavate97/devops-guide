# Phase 08 (Part 2) — Shared Libraries, Security, Containers, Kubernetes & Hybrid CI/CD

## 8.3 Shared Libraries & Safe Credentials Handling

### A. Centralizing CI/CD Across Dozens of Microservices

Copying a 200-line `Jenkinsfile` into 60 Spring Boot repositories creates impossible security-patch toil: updating a Trivy flag or Maven mirror requires 60 pull requests. **Shared Libraries** extract standard workflow logic into a dedicated Git repository governed by Platform Engineering `CODEOWNERS`:

- **`vars/*.groovy`** — global pipeline entrypoints (e.g., `vars/nexusSpringPipeline.groovy`) callable as a single 6-line `Jenkinsfile`.
- **`src/com/nexusflow/*.groovy`** — reusable helper classes (version parsing, Slack payloads, Helm wrappers).
- **`resources/`** — static templates loaded via `libraryResource`.

> [!IMPORTANT]
> **Pin Shared Libraries to Immutable Release Tags (`@Library('nexus-shared-lib@v1.0.0') _`).** Never reference `@main` on production jobs—a bad library commit immediately breaks every service build across the company.

### B. Secret Interpolation Vulnerability (Groovy Double vs. Single Quotes)

One of the most frequent Jenkins CVEs/audit findings is **accidental credential leakage via Groovy GString interpolation**:

```groovy
// UNSAFE: Groovy interpolates $TOKEN BEFORE launching bash — prints warning & risks leak!
sh "curl -H 'Authorization: Bearer ${TOKEN}' https://api.nexusflow.example/deploy"

// SAFE: Single quotes pass literal $TOKEN to bash; Jenkins masks the environment variable!
sh 'curl -H "Authorization: Bearer $TOKEN" https://api.nexusflow.example/deploy'
```

## 8.4 Pipeline Security, RBAC & Disaster Recovery

1. **Zero Controller Execution:** `numExecutors: 0` + ephemeral pod agents destroyed after every build (`workspace/` wiped automatically).
2. **Role-Based Access Control (RBAC) + Folder Isolation:** Pair **role-strategy** or **Folders** plugin so Team A credentials live inside `/team-a/` folder scope—preventing Team B jobs from referencing production tokens.
3. **Groovy Sandbox Enforcement:** Never disable script approval globally for developers. Restrict trusted unscoped Groovy execution strictly to the Platform Engineering `nexus-shared-lib` repository.
4. **Plugin Governance & CVE Patching:** Audit plugins quarterly, remove abandoned plugins, freeze tested versions in `plugins.txt`, and verify Jenkins LTS advisories monthly.
5. **Backup & DR (3-2-1-1-0):** Back up `$JENKINS_HOME` (excluding `workspace/` and ephemeral build caches) nightly to immutable encrypted S3 (Phase 04). Because **JCasC** defines plugins, security realms, folders, and agent clouds in Git, full controller recovery onto a fresh VM/cluster takes **`< 10 minutes`**.

## 8.5 Jenkins with Docker, Kubernetes & Hybrid GitHub Actions

- **Docker Builds Inside Jenkins Agents:** **Never mount `/var/run/docker.sock`** into untrusted PR build pods—Docker socket access equals full root on the Kubernetes worker node. Use **rootless BuildKit (`buildkitd`)** or **Kaniko/Buildx remote builders**.
- **Kubernetes Ephemeral Pod Agents:** Each build spawns a fresh multi-container pod (`jnlp`, `maven`, `trivy`, `buildkit`), eliminating dirty shared state (`~/.m2` corruption, leftover secrets, version drift) and auto-scaling build capacity to zero overnight.
- **Hybrid Coexistence with GitHub Actions (Phase 07):** Many enterprises keep regulated legacy Spring Boot builds on **Jenkins `2.580.3`** while moving AI/FastAPI services, Terraform plans, and container attestation onto **GitHub Actions**—unifying both behind identical **ECR**, **Trivy**, **Cosign**, and **Argo CD** release gates.

## 8.6 Trade-Off Analysis & Production Troubleshooting Playbook

| Criteria | **Jenkins LTS `2.580.3`** | **GitHub Actions** | **GitLab CI** |
| :--- | :--- | :--- | :--- |
| **Hosting & Control** | Self-hosted (full VPC/air-gap control) | SaaS default (or self-hosted ARC) | SaaS or self-hosted Omnibus |
| **Maintenance Burden** | **High** (controller, JDK upgrades, plugin matrix) | **Low** (managed control plane) | Medium |
| **Extensibility** | 1,800+ plugins + Groovy Shared Libraries | Marketplace actions + reusable YAML | Built-in templates + components |
| **Cost Profile** | Compute-only + SRE headcount | Per-minute runner billing | Per-seat + runner compute |
| **Best Fit** | Air-gapped, regulated, legacy enterprise fleets | Modern cloud-native & AI teams | Unified SCM + CI + registry orgs |

| Failure Symptom | Likely Root Cause | Diagnostic Command / Check | Preventive Fix |
| :--- | :--- | :--- | :--- |
| **Controller OOM / UI hangs** | Heavy builds on controller or unbounded log/artifact growth | `jcmd <pid> VM.flags`; inspect `JENKINS_HOME/jobs/` disk | `numExecutors: 0`; `buildDiscarder`; offload JARs to ECR/Nexus |
| **`NotSerializableException`** | Non-serializable object (e.g., `JsonSlurper` result) kept across CPS step | Stack trace line in console log | Annotate helper with `@NonCPS` or convert to plain `Map`/`List` |
| **Pod Agent stuck `Offline`** | Missing RBAC, wrong JNLP image, network policy blocking port | `kubectl describe pod -n jenkins` & controller logs | Pin agent pod YAML template + verify egress to controller |
| **Secret leaked / warning** | Double-quoted Groovy `sh "... ${SECRET}"` | Console output `Warning: A secret was passed to "sh"` | Always use single quotes `'... $SECRET'` |
| **Plugin upgrade breaks UI** | Unpinned transitive plugin version drift | `jenkins.err.log` & startup exception trace | Pin `plugins.txt`, test upgrades on staging controller first |
