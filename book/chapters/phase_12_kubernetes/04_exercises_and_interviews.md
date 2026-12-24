# Phase 12 (Part 4) — Exercises and Interview Preparation

## 12.6 Practical Exercises (Section H)
- **Beginner:** (1) Deploy `order-service` on `kind`/`minikube`/`k3s` and inspect `kubectl describe`; (2) compare `startupProbe`/`readinessProbe`/`livenessProbe`; (3) test `ConfigMap` vs `Secret`; (4) trigger `CrashLoopBackOff` and inspect `--previous` logs.
- **Intermediate:** (5) Render `charts/order-service` with `helm template` and validate via `kubeconform -strict`; (6) prove default-deny `NetworkPolicy` blocks unauthorized pod curls; (7) test `HPA` scaling under synthetic load; (8) write a `PDB` and run `kubectl drain --ignore-daemonsets`.
- **Advanced:** (9) Migrate a legacy `ingress-nginx` manifest to **Gateway API `HTTPRoute`**; (10) test **EKS Pod Identity** reading an AWS secret with zero static keys; (11) verify `restricted` PSS namespace label rejects privileged pods; (12) architect Karpenter `NodePool` mixing Spot/On-Demand + Graviton + GPU tainted nodes!

## 12.7 Interview Preparation (Section I)
1. **Why shouldn't `livenessProbe` hit the database?** A brief DB blip causes Kubernetes to kill *every* app pod simultaneously (retry storm!). Keep DB checks in **`readinessProbe`** (removes pod from Service endpoints safely) and keep `livenessProbe` strictly process-local!
2. **Why is `ingress-nginx` no longer recommended for new clusters?** Community `kubernetes/ingress-nginx` retired in **March 2026** with zero further CVE patches. Standardize on **Gateway API** (`Gateway`, `HTTPRoute`).
3. **Helm 3 vs Helm 4 status?** Helm 4 shipped late 2025 (WASM plugins, `slog`, OCI improvements); **Helm 3 security EOL is Feb 10, 2027**.
4. **Why set `resources.requests` and `limits` carefully on JVM pods?** Scheduler places pods based on **`requests`**; cgroup v2 enforces **`limits.memory`** (OOM `137`). Avoid tight `limits.cpu` on latency-sensitive APIs if CFS/cgroup throttling causes p99 spikes!
5. **EKS Pod Identity vs. IRSA?** Both grant per-pod IAM credentials via STS; **EKS Pod Identity** simplifies multi-cluster trust policies and eliminates per-cluster OIDC provider ARN boilerplate!
6. **How does `etcd` failure impact running pods?** Existing pods keep serving traffic via `kubelet`/`kube-proxy`, **but no scheduling, scaling, secret updates, or mutations work** until `etcd` quorum is restored!
7. **Why do EKS clusters need `/20` subnets?** AWS **VPC CNI** assigns every pod a real VPC ENI IP address; small `/24` subnets exhaust IPs rapidly!
8. **How does `readOnlyRootFilesystem: true` + `drop: [ALL]` + `Seccomp RuntimeDefault` protect clusters?** Blocks runtime tampering, SUID escalation, and unnecessary kernel syscalls—matching PSS `restricted`.
