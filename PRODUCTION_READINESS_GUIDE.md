# NexusFlow Production Readiness & Hardening Guide

> **Purpose:** Step-by-step operational runbook taking the **reference repository** (`Modern_DevOps_Software_AI_Engineering_Complete_Guide.pdf` + `projects/phase-01-*` through `phase-20-*`) from **offline-verified blueprints** to a **live, audited, production-grade enterprise platform**.  
> **Baseline:** December 2026 verified versions (`Ubuntu 26.04/24.04 LTS`, `Java 25 / Spring Boot 4.2.1`, `FastAPI 0.168.x`, `PG 18`, `Kafka 4.2.0 KRaft`, `Terraform >=1.10` / `AWS ~>6.0`, `EKS 1.37` / `K8s v1.38` / `Helm 4` / `Gateway API`, `Argo CD v3.6.7`, `Prometheus v3.17`, `Loki v3.7`, `OTel v0.167`, `Trivy v0.77`, `Cosign v3.1`, `Kyverno v1.20`, `OpenBao v2.7` / `Vault v2.2`, `MLflow v3.18`, `KServe v0.17`, `vLLM v0.35`, `LiteLLM v1.108.35 LTS`, `Qdrant v1.20` / `pgvector v1.0`, `Temporal v1.33`, `Langfuse v4`).

---

## Promotion Pipeline Overview

```mermaid
flowchart TB
    S0["Stage 0: Repo Offline Checks (Already Passing: 20/20 Tests & Validators)"] --> S1["Stage 1: Local Linux / Docker / Kind Sandbox"]
    S1 --> S2["Stage 2: AWS Staging IaC + IAM Access Analyzer"]
    S2 --> S3["Stage 3: Real DevSecOps Supply Chain + GitOps Prod Gate"]
    S3 --> S4["Stage 4: Replace AI/ML/RAG/Agent Teaching Stubs"]
    S4 --> S5["Stage 5: Load, DAST, Chaos & DR Restore Game Day"]
    S5 --> GO["Go-Live Sign-Off Gate -> Production Cutover"]
```

---

## 0. Mandatory Remediation Table (Verified Placeholders & Demo Shortcuts)

Every item below was scanned directly from `projects/`. **All 11 exact source lines (9 grouped items below) must be resolved before production cutover:**

| File & Line | Current Demo / Placeholder Value | Risk if Unchanged | Required Production Replacement |
| :--- | :--- | :--- | :--- |
| `projects/phase-10-terraform-aws/envs/prod/main.tf:13` | `bucket = "nexusflow-tfstate-prod-replace-me"` | `terraform init` fails or collides | Unique org-owned S3 bucket with Versioning, SSE-KMS, Block Public Access & `use_lockfile = true` |
| `projects/phase-10-terraform-aws/envs/prod/main.tf:53` | `bucket_name = "nexusflow-backups-prod-replace-me"` | Apply fails | Unique encrypted S3 bucket with **Object Lock (Compliance Mode)** |
| `projects/phase-12-kubernetes-eks/charts/order-service/values.yaml:6` | `tag: "sha-replace-me"` | `ImagePullBackOff` | Pin immutable **`image.digest: "sha256:..."`** written by CI |
| `projects/phase-13-gitops-argocd/argocd/applicationset-envs.yaml:16` | `autoSync: "false"` inside `elements` while `syncPolicy.automated` stays active | Prod auto-syncs without manual approval gate | Split `prod` into a dedicated `Application` / `ApplicationSet` **omitting** `syncPolicy.automated` |
| `projects/phase-14-observability/otel/otel-collector-config.yaml:25` | `insecure: true` on `otlp/jaeger` exporter | Plaintext traces on network | Enable TLS/mTLS (`ca_file`, `cert_file`, `key_file`) for all cross-node/remote exporters |
| `projects/phase-15-devsecops/workflows/devsecops-gate.yml:23` | `echo "gitleaks detect ..."` | Secrets not scanned | Run real `gitleaks` CLI or official action with `fetch-depth: 0` |
| `projects/phase-15-devsecops/workflows/devsecops-gate.yml:26-28` | `echo "trivy fs / config / cyclonedx ..."` | CVEs & SBOM not enforced | Run `aquasecurity/trivy-action` / pinned Trivy `v0.77.0` binary + upload real `sbom.cdx.json` |
| `projects/phase-15-devsecops/workflows/devsecops-gate.yml:30` | `echo "checkov -d ..."` | IaC misconfigs bypass PR | Run real `checkov -d projects/phase-10-terraform-aws --compact` |
| `projects/phase-15-devsecops/workflows/devsecops-gate.yml:48` | `echo "cosign sign ... REPLACE_DIGEST"` | Images unsigned | Push image first, capture digest output, sign via **Cosign `v3.1.7`** keyless OIDC |

---

## Stage 1 — Local Linux, Docker & Kubernetes Sandbox Verification

**Prerequisites:** Ubuntu `24.04`/`26.04` VM (Multipass/WSL2), Docker Engine/Desktop, `shellcheck`, `helm` (`v4`), `kind` (or `k3d`), `kubectl`, `kubeconform`, `trivy` (`v0.77.0`).

### 1.1 Verify Shell & Offline Suites
```bash
# Bash syntax + static lint on Phase 01 toolkit
shellcheck projects/phase-01-linux-admin-toolkit/scripts/*.sh
bash projects/phase-01-linux-admin-toolkit/tests/test_toolkit.sh

# Run Python capstone & unit tests across all phases
python projects/phase-20-enterprise-capstone/src/capstone_verifier.py
for d in projects/phase-*/tests; do
  echo "=== $d ==="
  python -m unittest discover -s "$d" -v || exit 1
done
```

### 1.2 Build & Scan Real Containers (Phase 09)
```bash
cp projects/phase-09-docker-stack/.env.example projects/phase-09-docker-stack/.env
# Edit .env with strong random POSTGRES_PASSWORD & valid KAFKA_CLUSTER_ID (kafka-storage.sh random-uuid)

docker compose -f projects/phase-09-docker-stack/docker-compose.yml config --quiet
docker compose -f projects/phase-09-docker-stack/docker-compose.yml up --build -d
docker compose -f projects/phase-09-docker-stack/docker-compose.yml ps

# Scan built image for HIGH/CRITICAL CVEs + generate CycloneDX SBOM
trivy image --exit-code 1 --severity HIGH,CRITICAL --ignore-unfixed nexusflow/order-service:0.2.0
trivy image --format cyclonedx --output /tmp/order-service.cdx.json nexusflow/order-service:0.2.0
```

### 1.3 Validate Helm 4 Chart, Kustomize & Local Kind Cluster (Phases 12–14)
```bash
helm lint projects/phase-12-kubernetes-eks/charts/order-service
helm template order-service projects/phase-12-kubernetes-eks/charts/order-service \
  | kubeconform -strict -ignore-missing-schemas

# Verify Kustomize builds cleanly for every environment
for env in dev staging prod; do
  kubectl kustomize "projects/phase-13-gitops-argocd/kustomize/overlays/$env" > /dev/null
done

# Create disposable Kind cluster & install Argo CD v3.6.7 (Server-Side Apply!)
kind create cluster --name nexus-staging
kubectl create namespace argocd
kubectl apply -n argocd --server-side --force-conflicts \
  -f https://raw.githubusercontent.com/argoproj/argo-cd/v3.6.7/manifests/install.yaml

# Enforce Pod Security Standards 'restricted' on app namespaces
for ns in nexus-dev nexus-staging nexus-prod; do
  kubectl create namespace "$ns" --dry-run=client -o yaml | kubectl apply -f -
  kubectl label namespace "$ns" pod-security.kubernetes.io/enforce=restricted --overwrite
done
```

### 1.4 Verify Observability Compose Stack (Phase 14)
```bash
docker compose -f projects/phase-14-observability/docker-compose.yml up -d
curl -fsS http://127.0.0.1:9090/-/ready
curl -fsS http://127.0.0.1:3000/api/health
```

> **Note:** On `otlp/jaeger` inside `projects/phase-14-observability/otel/otel-collector-config.yaml`, replace `insecure: true` with TLS/mTLS certificates before deploying across Kubernetes nodes or VPC subnets.

---

## Stage 2 — AWS Staging Provisioning & IAM Policy Validation

**Prerequisites:** Dedicated AWS **non-production/staging** account (never test directly inside production), AWS CLI v2 authenticated via SSO/IAM Identity Center (no root keys!), Terraform `>= 1.10.0`, `checkov`.

### 2.1 Mandatory IAM Access Analyzer Validation (Phase 11)
Offline JSON checks **do not** prove IAM semantic correctness. Run **both** checks before creating roles:
```bash
aws accessanalyzer validate-policy \
  --policy-type IDENTITY_POLICY \
  --policy-document file://projects/phase-11-aws-ha-fullstack/iam/app-secrets-policy.json

aws accessanalyzer validate-policy \
  --policy-type RESOURCE_POLICY \
  --policy-document file://projects/phase-11-aws-ha-fullstack/iam/ecs-task-execution-trust.json
```
- **Pass criteria:** Zero `ERROR` and zero unresolved `SECURITY_WARNING` findings; confirm `aws:SourceAccount` (and `aws:SourceArn` where supported) is present on service trust policies; verify `iam:PassRole` is never scoped to `Resource: "*"`.

### 2.2 Bootstrap Remote State & Validate Terraform (Phases 10–11)
1. Create the encrypted, versioned state bucket once (separate break-glass IAM policy; Block Public Access ON; KMS encryption ON; Object Lock optional for backup bucket, mandatory for backups!).
2. Replace `nexusflow-tfstate-prod-replace-me` and `nexusflow-backups-prod-replace-me` in `projects/phase-10-terraform-aws/envs/prod/main.tf` (use separate `envs/staging/` for staging!).
3. Run static tests, security scans, and plan:
```bash
terraform -chdir=projects/phase-10-terraform-aws/modules/vpc init -backend=false
terraform -chdir=projects/phase-10-terraform-aws/modules/vpc test

checkov -d projects/phase-10-terraform-aws --compact
trivy config --exit-code 1 --severity HIGH,CRITICAL projects/phase-10-terraform-aws

terraform -chdir=projects/phase-10-terraform-aws/envs/prod init
terraform -chdir=projects/phase-10-terraform-aws/envs/prod fmt -check -recursive
terraform -chdir=projects/phase-10-terraform-aws/envs/prod validate
terraform -chdir=projects/phase-10-terraform-aws/envs/prod plan -out=tfplan
# Inspect tfplan line-by-line for unexpected destroys before applying!
```
4. Confirm in staging AWS account:
   - **S3 Gateway Endpoint** attached to private route tables (eliminates NAT per-GB fees).
   - **RDS PostgreSQL 18 Multi-AZ** has `publicly_accessible = false`, `storage_encrypted = true`, `deletion_protection = true`, and password managed by Secrets Manager.
   - **EC2 Launch Templates** enforce **IMDSv2** (`http_tokens = "required"`).
   - **ALB** enforces `drop_invalid_header_fields = true` and TLS 1.3 policy.
   - **GitHub Actions OIDC** role trust restricts `token.actions.githubusercontent.com:sub` to exact org/repo/branch/environment!

---

## Stage 3 — Production Supply Chain, Kyverno & GitOps Approval Gate

### 3.1 Harden `projects/phase-15-devsecops/workflows/devsecops-gate.yml`
- Replace all `echo` lines (lines 23, 26–28, 30, 48) with real pinned tool actions/binaries (SHA-pinned 40-char commit SHAs, not mutable `@vX` tags!).
- Configure `id-token: write` **only** on the `sign-and-verify` job (keep workflow-level `permissions: contents: read`).
- Capture the pushed ECR/GHCR digest (`@sha256:...`) and sign it with **Cosign `v3.1.7`** (`cosign sign --yes "$IMAGE@$DIGEST"`), attach CycloneDX SBOM attestation, and open a PR updating `image.digest` in the GitOps config repo (never push directly to `prod`!).

### 3.2 Split `prod` Out of Auto-Sync (Phase 13)
In `projects/phase-13-gitops-argocd/argocd/applicationset-envs.yaml`:
- Keep `automated: { prune: true, selfHeal: true }` for `dev` and `staging`.
- Create a **separate `prod` Application / ApplicationSet** with **no `syncPolicy.automated:` block** (or require GitHub Ruleset `CODEOWNERS` + protected environment approval on the GitOps `prod` directory) so production changes strictly follow approved change windows.

### 3.3 Roll Out Kyverno `v1.20.0` Safely (`Audit` → `Deny`)
1. Deploy `projects/phase-15-devsecops/policies/require-nonroot-and-no-latest.yaml` initially with `validationActions: [Audit]`.
2. Add a Cosign signature verification `ValidatingPolicy` matching your GitHub OIDC issuer & repo regex.
3. Observe `PolicyReport` resources for **7–14 days**; remediate every non-compliant workload.
4. Switch `validationActions: [Deny]` on new deployments, and prove a test `:latest` root pod is rejected by the API server.

### 3.4 Secrets Zero-Static-Key Checklist (Vault `v2.2` / OpenBao `v2.7` + ESO)
- Enable KMS envelope encryption on EKS `etcd`.
- Configure **External Secrets Operator** `ClusterSecretStore` using **EKS Pod Identity** (zero static AWS keys!).
- Verify secret rotation updates running pods cleanly without downtime (reloader / graceful restart).

---

## Stage 4 — Replacing AI, ML, RAG & Agent Teaching Stubs (Phases 16–19)

| Phase | Current Offline Reference Stub | Production Replacement | Mandatory Production Gate |
| :--- | :--- | :--- | :--- |
| **16 — MLOps** | Synthetic churn dataset + JSON registry (`train_pipeline.py`) | Real S3/warehouse dataset tracked by **DVC `v3.67.1`**; **MLflow `v3.18.2`** (PG + S3); **Airflow `v3.4.1`** Task SDK | Chronological split (no leakage), fixed seed, dataset SHA-256, F1 + slice fairness gate before `@champion` alias |
| **17 — ML Serving** | Zero-dep stdlib HTTP server (`serving.py`) | **`fastapi_app.py`** (`FastAPI 0.168.x` Debian Slim) or **KServe `v0.17`**, ONNX/Safetensors (never untrusted `pickle`), **Evidently AI** batch drift | Shadow mode `@challenger`, PSI alert triage (check upstream schema bugs before retraining!), warm replicas |
| **18 — LLMOps** | In-memory token bucket + pricing dict (`llm_gateway.py`) | **LiteLLM `v1.108.35 LTS`** (or `v1.114.2+` patched Dec 2026) fronting **`vLLM v0.35.0`** (`FP8`, `/dev/shm: 8Gi`, DCGM exporter) + hosted fallback | Redis-backed distributed TPM limiter, per-tenant daily USD hard stop, SSE `proxy_buffering off` |
| **19 — RAG & Agents** | Hash embeddings + in-memory chunks (`rag_agent_platform.py`) | Real embedding model + **`pgvector v1.0.0`** (HNSW iterative) or **`Qdrant v1.20.4`** (native BM25 + TurboQuant); **Spring AI `2.1.1` / LangGraph `1.3.6`**; **Temporal `v1.33.0`**; **Langfuse `v4`** | Pre-filter `tenant_id` **inside DB query**, cross-encoder reranker, golden eval set (`Recall@K`, faithfulness), red-team indirect prompt-injection tests, `max_steps` + idempotency keys + HITL gate |

---

## Stage 5 — Pre-Launch Validation Drills (Load, DAST, Chaos & DR)

Run **all 6 drills** inside staging and attach timestamped outputs to your release ticket:

1. **Load & Tail-Latency Test (`k6` / `locust`):** Drive `2×` expected peak RPS against Order API, ML `/predict`, and LLM gateway SSE stream; verify `p95/p99` SLO compliance, HikariCP pool stability, HPA scale-out speed, and zero `OOMKilled` (`137`).
2. **Dynamic Security Scan (`OWASP ZAP`):** Run baseline/OpenAPI scan against staging HTTPS endpoint with a read-only test JWT; fix any High/Medium header, auth, or injection findings.
3. **Negative Admission Test:** Attempt to apply a `privileged: true` pod, a `:latest` image tag, and an unsigned image digest — confirm **PSS `restricted` + Kyverno `v1.20.0`** reject all three!
4. **Prompt-Injection & Cross-Tenant Red-Team Test:** Run adversarial queries and poisoned documents across two staging tenants (`acme` vs `globex`); confirm `0` cross-tenant chunks retrieved, `0` unapproved destructive tool calls, and `BLOCKED` spans visible in **Langfuse `v4`**.
5. **Isolated DR Restore Game Day (3-2-1-1-0):** Restore last night's encrypted **RDS PostgreSQL 18** snapshot + **S3 Object Lock** backups into an isolated VPC; verify row counts, `pgvector` index health, and record *measured* **RPO/RTO** vs Tier-0 targets (`<= 5 min` / `<= 15 min`).
6. **Canary Rollback & Kill-Switch Drill:** Inject synthetic `5xx` errors during an **Argo Rollouts** canary and verify automatic rollback; trigger LiteLLM `TPM=0` / agent `max_steps=0` kill switch and verify spend stops immediately!

---

## Production Go-Live Sign-Off Gate

| # | Gate Item | Evidence Artifact Required | Owner | Ready? |
| :-: | :--- | :--- | :--- | :---: |
| 1 | All 11 placeholders/echo stubs remediated | Merged PR diff (`0` hits on repo scan) | Platform Lead | `[ ]` |
| 2 | IAM Access Analyzer clean (`0` errors) | CLI JSON output attached to PR | Cloud Security | `[ ]` |
| 3 | Trivy HIGH/CRITICAL = `0` + SBOM + Cosign signed | CI attestation + Rekor log URL | DevSecOps | `[ ]` |
| 4 | Kyverno `ValidatingPolicy` in `Deny` mode | Denied test pod event screenshot/log | Platform Lead | `[ ]` |
| 5 | `prod` Argo CD app requires explicit approval | `argocd app get` + Ruleset check | Release Mgr | `[ ]` |
| 6 | OTel/Prom/Loki/Langfuse TLS + SLO alerts live | Firing synthetic test page received | SRE On-Call | `[ ]` |
| 7 | `k6` load test & ZAP DAST passed | Test report URL | QA / Security | `[ ]` |
| 8 | Cross-tenant RAG + injection red-team passed | Red-team summary + Langfuse trace IDs | AI Security | `[ ]` |
| 9 | Isolated PG18 + S3 restore measured within RPO/RTO | DR Game Day report | SRE Lead | `[ ]` |
| 10 | AWS Budgets anomaly + LiteLLM USD caps active | Budget & TPM config export | FinOps / Eng Mgr | `[ ]` |

---

## First 7 Days Post-Launch Watchlist

- **Daily (09:00 UTC):** Check **30-day SLO error budget remaining** (`> 25%` green; `< 25%` freeze risky migrations), Alertmanager silence hygiene, and **Langfuse `v4`** guardrail/refusal spikes.
- **Cost & Saturation:** Verify **NAT Gateway egress** stays low (S3 Gateway Endpoint working!), check **`DCGM_FI_DEV_GPU_UTIL`** (flag idle `< 15%` GPUs), prune any high-cardinality Prometheus/Loki labels spotted in TSDB status, and review AWS Cost Anomaly Detection alerts.
- **Day 7 Retro:** Hold a 30-minute review comparing actual p99 latency, LLM token cost per 1k requests, and alert noise against pre-launch baselines; tune SLO/HPA thresholds from real production data.
