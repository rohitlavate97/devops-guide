# Phase 13 (Part 3) — Exercises and Interview Preparation

## 13.3 Exercises (Section H)
- **Beginner:** (1) Install Argo CD `v3.6.7` on `kind`/`k3s`; (2) inspect `OutOfSync` after `kubectl scale`; (3) explain `prune` vs `selfHeal`; (4) compare `base` + `overlays` in `kubectl kustomize`.
- **Intermediate:** (5) Apply `appproject-nexusflow.yaml` and confirm unauthorized namespace sync fails; (6) deploy `applicationset-envs.yaml` generating `dev`/`staging`/`prod`; (7) perform a `git revert` rollback; (8) add a sync-wave `-1` DB migration Job.
- **Advanced:** (9) Wire **Argo Rollouts** Canary + Prometheus `AnalysisTemplate` error-rate abort (Phase 14); (10) enable GitHub commit-signature verification in Argo CD `AppProject`; (11) add Phase 07 CI job updating only `overlays/dev` image digest; (12) troubleshoot a stuck `ComparisonError` via `argocd-repo-server` logs.

## 13.4 Interview Preparation (Section I)
1. **Push CI/CD vs. Pull GitOps?** Push gives external CI runners cluster-admin tokens and misses post-deploy drift; Pull GitOps keeps credentials inside the cluster, eliminates drift continuously, and makes Git the immutable audit log.
2. **Why `git revert` instead of `argocd app rollback`?** With `selfHeal: true`, manual rollback is immediately overwritten by Git's desired state!
3. **Why separate app code and GitOps manifest repos?** Avoids infinite CI loops and enforces least-privilege separation between coding and prod release approval.
4. **How does `ApplicationSet` improve on App-of-Apps?** Generates N `Application` objects declaratively via `list`/`git`/`clusters` generators without hand-maintaining boilerplate YAML per environment.
5. **What does `argocd.argoproj.io/sync-wave` solve?** Deterministic ordering (namespaces/CRDs `-2`, secrets/migrations `-1`, apps `0`, post-checks `1`).
6. **Canary vs. Blue-Green?** Canary exposes a small % of live users first with metric-gated auto-abort (minimal blast radius); Blue-Green runs 2 full stacks for instant swap (2× compute cost!).
