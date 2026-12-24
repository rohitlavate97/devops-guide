# Phase 12 — Kubernetes and Advanced Container Orchestration

> **Verified Phase 12 Baseline (December 2026):**  
> **Kubernetes:** **`v1.38`** (*"The Lotus of the Heart"*, Dec 16, 2026 — stable Pod-level resources & in-place resizing, `kuberc`, DRA!)  
> **Amazon EKS:** **`1.37`** (standard support: `1.37`, `1.36`, `1.35`; `<= 1.34` incurs `$0.60/hr` extended support!)  
> **Helm:** **Helm `4`** (Helm 3 security EOL **Feb 10, 2027**!)  
> **Traffic Routing:** **Kubernetes Gateway API** (`Gateway`, `HTTPRoute`) — **community `kubernetes/ingress-nginx` retired March 2026!**  
> **Companion Project:** `projects/phase-12-kubernetes-eks/`

---

## 12.1 Architecture: Control Plane & Worker Nodes (Topics 1–9)

```mermaid
flowchart TB
    subgraph CP["Control Plane (Managed by AWS in EKS)"]
        API["kube-apiserver (REST / AuthN / AuthZ / Admission)"]
        ETCD[("etcd (Raft KV Cluster State)")]
        SCH["kube-scheduler (Affinity / Taints / Topology)"]
        CM["kube-controller-manager (Reconcile Loops)"]
        API <--> ETCD
        SCH --> API
        CM --> API
    end

    subgraph WN["Worker Nodes (EC2 / Karpenter / Bottlerocket)"]
        KLT["kubelet (runs Pods via containerd)"]
        KPX["kube-proxy / Cilium eBPF (Service VIP routing)"]
        POD["Pods (App + Sidecars, Namespaces + cgroups v2)"]
        KLT --> POD
        KPX --> POD
    end

    API <--> KLT
    API <--> KPX
```

- Every write passes through **`kube-apiserver`** → **AuthN → AuthZ (RBAC) → Mutating/Validating Admission (Pod Security Admission!)** → persisted in **`etcd`**. Controllers continuously reconcile **actual state** toward **desired state**!

## 12.2 Workloads, Config, Storage & Networking (Topics 10–24)

- **Core Workloads:** `Pod` (smallest unit) → `ReplicaSet` → **`Deployment`** (stateless rolling updates) | **`StatefulSet`** (stable DNS + PVC per pod for Kafka/PostgreSQL!) | **`DaemonSet`** (1 pod/node: log collectors, CNI, GPU exporter!) | **`Job` / `CronJob`** (batch & ML training/backups!).
- **Config & Secrets:** `ConfigMap` (non-secret) vs. `Secret` (**base64 encoded, NOT encrypted unless KMS envelope encryption enabled!** — prefer External Secrets Operator + AWS Secrets Manager/Vault in Phase 15!).
- **Storage:** `StorageClass` (`ebs.csi.aws.com`, `gp3`!) → `PersistentVolumeClaim (PVC)` → dynamically provisioned `PersistentVolume (PV)`.
- **Services:** `ClusterIP` (internal), `NodePort` (rarely prod), `LoadBalancer` (provisions NLB/ALB), Headless (`clusterIP: None` for StatefulSets).
- **Ingress → Gateway API (CRITICAL 2026 Shift):** Community **`kubernetes/ingress-nginx` reached EOL in March 2026** (no security patches!). For all new clusters, adopt **Gateway API (`GatewayClass` → `Gateway` → `HTTPRoute`)** backed by Envoy Gateway, Cilium, Traefik, or AWS Gateway API Controller.
- **Health Probes:** **`startupProbe`** (slow JVM/LLM cold boot!) + **`readinessProbe`** (traffic gating—*never* kill a pod just because DB blipped!) + **`livenessProbe`** (restarts wedged deadlocks only!).
