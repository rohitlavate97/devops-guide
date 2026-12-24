# NexusFlow GitOps with Argo CD v3.6.7 — Phase 13 Project

Contains scoped `AppProject`, multi-env `ApplicationSet`, Kustomize `base` + `{dev,staging,prod}` overlays, Argo Rollouts Canary manifest, and offline validator.

```bash
python scripts/validate_gitops.py
kubectl kustomize kustomize/overlays/prod   # with kubectl/kustomize installed
```
