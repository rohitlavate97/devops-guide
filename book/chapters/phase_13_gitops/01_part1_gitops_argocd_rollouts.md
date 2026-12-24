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
