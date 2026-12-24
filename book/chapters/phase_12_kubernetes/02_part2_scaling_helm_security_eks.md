# Phase 12 (Part 2) — Scaling, Helm 4, Security, Delivery Strategies, EKS & Troubleshooting

## 12.3 Autoscaling, Scheduling & Availability (Topics 25–26, 30–31)

- **HPA** (scales replicas on CPU/memory/custom PromQL/queue depth!) + **VPA** (right-sizes CPU/mem requests — aided by K8s `1.38` stable **in-place pod resizing**!).
- **Cluster Autoscaler vs. Karpenter (EKS):** **Karpenter** provisions right-sized EC2/Spot/Graviton/GPU nodes directly in seconds bypassing slow ASG node groups!
- **Scheduling:** `affinity`/`podAntiAffinity` (spread replicas across AZs!), `topologySpreadConstraints`, `taints`/`tolerations` (dedicate GPU nodes strictly to AI pods!).
- **PodDisruptionBudget (`PDB`):** `minAvailable: 1` (or `maxUnavailable: 1`) prevents node drains from dropping 100% of replicas simultaneously!

## 12.4 Helm 4, RBAC, NetworkPolicies & Pod Security (Topics 27–29, 35–36)

- **Helm 4** (Helm 3 security EOL **Feb 10, 2027**!): WASM plugins, `slog` logging, OCI chart registries.
- **RBAC:** Least-privilege `Role`/`RoleBinding` (namespaced!) over `ClusterRole`; dedicated `ServiceAccount` per app (`automountServiceAccountToken: false` when K8s API isn't needed!).
- **NetworkPolicies:** Kubernetes is flat allow-all by default! Apply **default-deny ingress/egress** per namespace, allowing only DNS (UDP/TCP 53), Gateway ingress, and DB/Kafka egress!
- **Pod Security Standards (`restricted`):** Enforce `runAsNonRoot: true`, `allowPrivilegeEscalation: false`, `readOnlyRootFilesystem: true`, `capabilities: { drop: ["ALL"] }`, `seccompProfile: { type: RuntimeDefault }`.
- **Amazon EKS `1.37` Architecture:** Managed control plane across 3 AZs, **VPC CNI** (1 VPC IP/pod → remember Phase 02 `/20` subnets!), **EKS Pod Identity** (simpler successor to IRSA for pod IAM roles!), **CoreDNS**, **EBS CSI driver**, and **stay within standard support (`1.35–1.37`) to avoid `$0.60/hr` extended-support fees!**

## 12.5 Rollout Strategies & Troubleshooting (Topics 32–34, 36)

- **RollingUpdate** (`maxUnavailable: 0, maxSurge: 1` zero downtime) | **Blue-Green** (instant cutover/rollback, 2× compute) | **Canary** (5% → 25% → 100% traffic via Gateway API / Argo Rollouts — Phase 13!).

| Symptom | Usual Root Cause | First Command |
| :--- | :--- | :--- |
| **`CrashLoopBackOff`** | App exception or exit `137` OOM | `kubectl logs <pod> --previous` + `describe pod` |
| **`ImagePullBackOff`** | Bad digest, missing ECR auth/pull secret, arch mismatch | `kubectl describe pod <pod>` |
| **`Pending`** | Insufficient CPU/RAM/GPU, PVC unbound, taint mismatch | `kubectl describe pod <pod>` (Events!) |
| **`502` / `503` on Service** | Selector mismatch or failing `readinessProbe` | `kubectl get endpointslice -l kubernetes.io/service-name=<svc>` |
| **External API slow (~5s)** | `ndots:5` DNS search-domain amplification | Tune `dnsConfig.options` (`ndots: "2"`) |
