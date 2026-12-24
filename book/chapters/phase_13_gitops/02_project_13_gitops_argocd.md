# Phase 13 (Part 2) — Industry Project 13: GitHub + Argo CD + Rollouts

```text
projects/phase-13-gitops-argocd/
├── argocd/
│   ├── appproject-nexusflow.yaml          # Scoped RBAC (clusterResourceWhitelist: [])
│   └── applicationset-envs.yaml           # Multi-env generator (dev / staging / prod)
├── kustomize/
│   ├── base/{deployment,service,kustomization}.yaml
│   └── overlays/{dev,staging,prod}/kustomization.yaml
├── rollouts/order-service-rollout.yaml    # Canary 10% -> 50% -> 100%, PSS restricted
├── scripts/validate_gitops.py             # Offline policy checker
└── tests/test_gitops.py                   # Automated unit test suite
```

## Companion Manifests (`argocd/applicationset-envs.yaml` & `rollouts/order-service-rollout.yaml`)

```yaml
apiVersion: argoproj.io/v1alpha1
kind: ApplicationSet
metadata:
  name: nexusflow-order-service
  namespace: argocd
spec:
  goTemplate: true
  generators:
    - list:
        elements:
          - env: dev
            autoSync: "true"
          - env: staging
            autoSync: "true"
          - env: prod
            autoSync: "false"
  template:
    metadata:
      name: "order-service-{{.env}}"
    spec:
      project: nexusflow
      source:
        repoURL: "https://github.com/rohitlavate97/devops-guide.git"
        targetRevision: main
        path: "projects/phase-13-gitops-argocd/kustomize/overlays/{{.env}}"
      destination:
        server: "https://kubernetes.default.svc"
        namespace: "nexus-{{.env}}"
      syncPolicy:
        automated:
          prune: true
          selfHeal: true
        syncOptions: [CreateNamespace=true, ServerSideApply=true]
```

> [!NOTE]
> **Production Hardening Note on `applicationset-envs.yaml`:** The sample declares an `autoSync: "false"` label for `prod` alongside `syncPolicy.automated` to keep the example compact. In strict regulated production, split `prod` into a **separate `Application` / `ApplicationSet` omitting `automated:`** so syncs wait for an explicit change-window approval!

## Execution & Offline Validation

```bash
python projects/phase-13-gitops-argocd/scripts/validate_gitops.py
python -m unittest discover -s projects/phase-13-gitops-argocd/tests -v

# On a live Kubernetes cluster (Argo CD v3.6.7)
kubectl create namespace argocd
kubectl apply -n argocd --server-side --force-conflicts \
  -f https://raw.githubusercontent.com/argoproj/argo-cd/v3.6.7/manifests/install.yaml
kubectl apply -f projects/phase-13-gitops-argocd/argocd/appproject-nexusflow.yaml
kubectl apply -f projects/phase-13-gitops-argocd/argocd/applicationset-envs.yaml
```
