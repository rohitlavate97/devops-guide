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
