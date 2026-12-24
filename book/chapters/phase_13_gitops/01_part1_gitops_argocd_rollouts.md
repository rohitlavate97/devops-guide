# Phase 13 — GitOps and Modern Deployment Engineering

> **Verified Phase 13 Baseline (December 2026):**  
> **Argo CD:** **`v3.6.7`** (Dec 15, 2026 — install via `kubectl apply --server-side --force-conflicts`)  
> **Progressive Delivery:** **Argo Rollouts** (Canary / Blue-Green + Prometheus `AnalysisTemplate`)  
> **Templating:** **Kustomize** (`base` + `overlays`) & **Helm 4**  
> **Companion Project:** `projects/phase-13-gitops-argocd/`

---

## 13.1 OpenGitOps Principles & Argo CD Internal Architecture

Push-based CI deployments require storing powerful `cluster-admin` kubeconfigs inside GitHub/Jenkins runners. **GitOps** inverts the trust boundary so the cluster **pulls** desired state continuously.

### The 4 OpenGitOps Principles

1. **Declarative:** The entire desired runtime topology (Deployments, Services, Gateway routes, RBAC, secrets references) is declared in versioned manifests — zero imperative `kubectl set image` scripts.
2. **Versioned and Immutable:** Git provides atomic commit history, PR review (`CODEOWNERS`), cryptographic commit signing, and one-command `git revert` rollbacks.
3. **Pulled Automatically:** Software agents inside the cluster pull approved manifests from Git over outbound HTTPS/SSH — **CI never receives inbound cluster-admin credentials!**
4. **Continuously Reconciled:** Controllers constantly diff **desired state** (Git) vs. **actual state** (Kubernetes API), surfacing drift (`OutOfSync`) and optionally self-healing manual `kubectl edit` mistakes automatically.

```mermaid
flowchart TB
    DEV["Developer PR -> CI Builds & Signs Image Digest"] --> GIT["GitOps Config Repo (Helm / Kustomize + Rulesets)"]
    GIT -- "Pull / Webhook" --> RS["argocd-repo-server (Renders Helm / Kustomize -> YAML)"]
    RS --> CTRL["argocd-application-controller (Diffs Desired vs Live, Reconciles)"]
    CTRL --> K8S["Kubernetes API (dev / staging / prod)"]
    API["argocd-server (UI / CLI / SSO / RBAC)"] <--> CTRL
    OPS["Platform Engineer"] --> API
```

- **Install (`v3.6.7`):** Use **Server-Side Apply** (`kubectl apply -n argocd --server-side --force-conflicts -f https://raw.githubusercontent.com/argoproj/argo-cd/v3.6.7/manifests/install.yaml`) because modern CRDs exceed classic client-side `last-applied-configuration` 256 KB annotation limits!

## 13.2 Repository Structure, Helm vs. Kustomize & Multi-Env Promotion

- **Separate App Repo vs. GitOps Repo:** Keeps application CI commits from triggering recursive loops and enforces distinct permissions (developers push code freely; only CI/approvers merge image-digest bumps into `prod`).
- **Kustomize vs. Helm 4:**

| Criteria | **Kustomize** | **Helm 4** | **Combined (Recommended!)** |
| :--- | :--- | :--- | :--- |
| **Mechanism** | Patch-based YAML overlays (`base` + `overlays/{dev,staging,prod}`) | Go-templated versioned chart packages | Helm chart rendered via Kustomize/Argo `Application` values |
| **Strength** | Zero template escaping bugs; native in `kubectl kustomize` | Reusable packaged releases across 50 services & vendor apps | Clean separation: vendor/app packaging + env patching |
| **Pitfall** | Duplicating patches if bases diverge | Complex nested `{{- if }}` templates hard to debug | Slightly more cognitive surface — keep overlays minimal |

## 13.3 Sync Lifecycle, Drift, Rollbacks, Security & Progressive Delivery

- **Sync Policies & Options:**
  - **`prune: true`** deletes cluster resources removed from Git (*use with care* on PVCs/Databases — protect stateful resources with `argocd.argoproj.io/sync-options: Prune=false`!).
  - **`selfHeal: true`** automatically reverts manual `kubectl scale` / `kubectl edit` drift back to Git!
  - **`ServerSideApply=true`** resolves field-manager conflicts and large CRD updates cleanly.
  - **Sync Waves (`argocd.argoproj.io/sync-wave: "-1"`):** Run schema migration `Job` (`PreSync` hook) *before* rolling out new Deployment pods (`0`).
- **Progressive Delivery (Argo Rollouts):** Replaces all-at-once rolling updates with controlled traffic shifting (`10% → pause → 50% → pause → 100%`) integrated with **Gateway API** weights and Prometheus **`AnalysisTemplate`** queries — aborting and rolling back automatically if p99 latency or 5xx burn rate breaches SLO thresholds!
- **GitOps Security:**
  - Scope every team inside an **`AppProject`** (`clusterResourceWhitelist: []`, allowed `destinations`, allowed `sourceRepos`).
  - **Never commit plaintext Secrets to Git!** Store references only (`ExternalSecret` synced by **ESO + Vault/OpenBao**, Phase 15, or SOPS/Sealed Secrets).
  - Require **GitHub Rulesets + `CODEOWNERS`** approvals on `overlays/prod/` PRs (Phase 03).

## 13.4 Trade-Off Analysis & Troubleshooting Playbook

| Symptom | Root Cause | Diagnostic Command | Fix |
| :--- | :--- | :--- | :--- |
| **`OutOfSync` stuck forever** | Mutating webhook / HPA modifying a Git-managed field | `argocd app diff <app>` | Add `ignoreDifferences` (e.g., `/spec/replicas` for HPA) |
| **Stuck `Progressing` / `Degraded`** | Failing `readinessProbe`, `ImagePullBackOff`, or hook deadlock | `kubectl describe rollout/deploy` + `argocd app get <app>` | Fix image/probe or revert Git commit |
| **`ComparisonError`** | Invalid Helm/Kustomize syntax or private repo auth failure | `argocd repo list` + `argocd-repo-server` logs | Fix template; test `kustomize build` in CI PRs |
| **App won't delete (hung)** | `resources-finalizer.argocd.argoproj.io` blocked on orphaned CRD/PVC | `kubectl get app <app> -o yaml` | Resolve blocked child resource before removing finalizer |
| **Rollout stuck paused** | Manual promotion gate or missing Prometheus metric query | `kubectl argo rollouts get rollout <name> -w` | Promote or inspect `AnalysisRun` failure logs |
