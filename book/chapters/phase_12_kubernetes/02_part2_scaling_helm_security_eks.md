# Phase 12 (Part 2) — Scaling, Helm 4, Security, EKS & Troubleshooting

## 12.3 Autoscaling, Scheduling & Disruption Protection

| Control | Level | Trigger / Mechanism | Production Guidance |
| :--- | :--- | :--- | :--- |
| **HPA** | Pod replicas | CPU/RAM or custom PromQL/OTel metric | Set `minReplicas: 2` across AZs; pair JVM with `MaxRAMPercentage=75.0` |
| **VPA** | Pod CPU/RAM sizing | Historical usage recommendations | Run **`Off`/`Initial`** recommendation mode on apps managed by HPA — never fight HPA on CPU! |
| **Karpenter / Cluster Autoscaler** | Worker Nodes | Unschedulable `Pending` pods | **Karpenter** provisions right-sized Graviton/Spot/GPU nodes in ~30–60s directly from EC2 API |
| **Affinity / Taints / Tolerations** | Placement | GPU nodes tainted `nvidia.com/gpu=true:NoSchedule` | Keep general web pods off expensive GPU instances! |
| **`topologySpreadConstraints`** | HA across AZs | `topologyKey: topology.kubernetes.io/zone` | Use `DoNotSchedule` for critical Tier-0 APIs |
| **`PodDisruptionBudget` (`PDB`)** | Voluntary drains | `minAvailable: 1` (or `66%`) | Protects uptime during EKS upgrades (`kubectl drain`) — never set `minAvailable: 100%` or drains hang forever! |

## 12.4 Helm 4, RBAC, NetworkPolicies & Amazon EKS 1.37

- **Helm 4 Status:** Released late 2025 with improved OCI support, WASM plugins, and structured `slog` logging. **Helm 3 security EOL is February 10, 2027**—migrate CI/CD templates to Helm 4 now. Always run `helm lint`, `helm template`, and `kubeconform -strict` before deployment.
- **RBAC Least Privilege:** Never bind `cluster-admin` to application `ServiceAccount`s. Set **`automountServiceAccountToken: false`** on every workload pod that does not call the Kubernetes API!
- **Default-Deny `NetworkPolicy`:** Kubernetes pods allow *all* pod-to-pod traffic by default! Deploy a baseline `policyTypes: ["Ingress", "Egress"]` default-deny policy per namespace, then whitelist only DNS (`UDP/TCP 53`), Gateway ingress, and specific DB/Kafka egress.
- **Pod Security Standards (`restricted`):** Enforce namespace label `pod-security.kubernetes.io/enforce: restricted` (`runAsNonRoot: true`, `allowPrivilegeEscalation: false`, `readOnlyRootFilesystem: true`, `capabilities.drop: ["ALL"]`, `seccompProfile.type: RuntimeDefault`).
- **Amazon EKS `1.37` Specifics:**
  - **AWS VPC CNI:** Every pod gets a real VPC subnet IP — always allocate **`/20` or `/19` private subnets** (or enable prefix delegation) so pod IP exhaustion never halts scaling!
  - **EKS Pod Identity vs. IRSA:** Prefer **EKS Pod Identity** for simpler multi-cluster IAM role associations without per-cluster OIDC provider ARN boilerplate.
  - **Release Strategy Comparison:** **RollingUpdate** (lowest cost, brief mixed-version window), **Blue-Green** (instant cutover, `2×` temp compute), **Canary** (progressive 5%→25%→50%→100% with PromQL metric gates — automated via Argo Rollouts in Phase 13!).

## 12.5 Kubernetes Production Troubleshooting Playbook

| Symptom | Most Likely Root Cause | First Diagnostic Command | Fix |
| :--- | :--- | :--- | :--- |
| **`CrashLoopBackOff` (`137`)** | cgroup v2 OOM kill (`limits.memory` too low) | `kubectl describe pod <p>` (Last State: `OOMKilled`) | Raise memory limit + tune JVM `MaxRAMPercentage=75.0` |
| **`CrashLoopBackOff` (`1`)** | App crash, missing env/Secret, bad config | `kubectl logs <p> --previous` | Fix config/secret; verify local `startupProbe` |
| **`ImagePullBackOff`** | Wrong digest, expired pull secret, Arm64/amd64 mismatch | `kubectl describe pod <p>` (Events) | Build multi-arch (`linux/amd64,linux/arm64`) + check ECR auth |
| **`Pending`** | Insufficient CPU/RAM/GPU, PVC unbound, taint mismatch | `kubectl describe pod <p>` (Events) | Inspect Karpenter `NodePool` limits & tolerations |
| **`502`/`503` on Service** | Label selector mismatch or failing `readinessProbe` | `kubectl get endpointslice -l kubernetes.io/service-name=<svc>` | Match selector labels & probe port/path |
| **External API slow (`~5s`)** | `ndots:5` DNS search-domain amplification | Exec `cat /etc/resolv.conf` inside debug pod | Set `dnsConfig.options: [{ name: ndots, value: "2" }]` |
| **Node upgrade drain stuck** | `PDB` blocks eviction (`minAvailable == replicas`) | `kubectl get pdb -A` | Lower `minAvailable` or scale `replicas + 1` |
