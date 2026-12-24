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
