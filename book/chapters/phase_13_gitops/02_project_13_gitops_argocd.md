# Phase 13 (Part 2) — Industry Project 13: GitHub + Argo CD + Rollouts (`projects/phase-13-gitops-argocd/`)

- **Artifacts:** `argocd/appproject-nexusflow.yaml` (scoped RBAC project), `argocd/applicationset-envs.yaml` (auto-generates `dev`/`staging`/`prod` apps with `selfHeal: true`), `kustomize/base/` + `kustomize/overlays/{dev,staging,prod}/kustomization.yaml`, `rollouts/order-service-rollout.yaml` (Canary 10%→50%→100% + auto-pause!), `scripts/validate_gitops.py`.
- **Approval Flow:** PR changing `kustomize/overlays/prod/kustomization.yaml` digest requires `CODEOWNERS` approval (Phase 03 Ruleset) → Argo CD reconciles automatically!
- **Argo CD `v3.6.7` Install:** `kubectl apply -n argocd --server-side --force-conflicts -f https://raw.githubusercontent.com/argoproj/argo-cd/v3.6.7/manifests/install.yaml`.
