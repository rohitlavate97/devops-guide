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
