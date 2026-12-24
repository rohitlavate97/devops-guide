# Phase 12 — Kubernetes and Advanced Container Orchestration

> **Verified Phase 12 Baseline (December 2026):**  
> **Kubernetes:** **`v1.38`** | **Amazon EKS:** **`1.37`** (`1.35–1.37` standard support)  
> **Packaging & Traffic:** **Helm 4** (Helm 3 security EOL **Feb 10, 2027**) | **Gateway API `v1`** (`Gateway`/`HTTPRoute` — **`kubernetes/ingress-nginx` retired March 2026!**)  
> **Security & Auth:** **EKS Pod Identity** | **Pod Security Standards (`restricted`)** | Default-deny `NetworkPolicy`  
> **Companion Project:** `projects/phase-12-kubernetes-eks/`

---

## 12.1 Control Plane, Worker Nodes & Request Lifecycle

Kubernetes is a **declarative reconciliation engine** operating over an etcd-backed REST API. Every `kubectl apply` simply writes desired state; controllers continuously drive actual cluster state to match.

```mermaid
flowchart TB
    DEV["kubectl / Helm 4 / Argo CD"] --> API["kube-apiserver (AuthN, AuthZ/RBAC, Admission/Kyverno)"]
    API <--> ETCD[("etcd (Raft Quorum — Cluster Source of Truth)")]
    SCH["kube-scheduler (Filter -> Score -> Bind Node)"] <--> API
    CM["kube-controller-manager (ReplicaSet, Deployment, Job, Endpoints)"] <--> API

    subgraph NODE["Worker Node (Ubuntu / Bottlerocket / AL2023)"]
        KBL["kubelet (Syncs PodSpecs -> containerd)"]
        KPX["kube-proxy / Cilium eBPF (Service VIP routing)"]
        CTD["containerd (OCI runtime -> Pod + Pause container)"]
    end

    API <--> KBL
    KBL --> CTD
    API <--> KPX
```

- **Control Plane Components:**
  - **`kube-apiserver`:** The *only* component talking directly to `etcd`; enforces Authentication, RBAC, Mutating/Validating Admission (including **Kyverno `v1.20.0`**), and schema validation.
  - **`etcd`:** Raft-consistent key-value database storing all cluster objects. If `etcd` loses quorum, **existing pods keep serving traffic**, but no scheduling, scaling, secret updates, or mutations work!
  - **`kube-scheduler`:** Picks the optimal node using filtering (CPU/RAM/taints/affinity) + scoring (zone spread, bin-packing).
  - **`kube-controller-manager`:** Hosts reconciliation loops keeping `ReplicaSets`, `Deployments`, `EndpointSlices`, and `Jobs` converged.
- **Worker Node Components:** **`kubelet`** manages pod lifecycles via CRI (`containerd`) and executes probes; **`kube-proxy`** (or **Cilium eBPF** replacing `iptables`) programs Service VIP forwarding.

## 12.2 Workloads, Storage, Config, Health Probes & Gateway API

| Object | Primary Role | Production Note |
| :--- | :--- | :--- |
| **`Pod` / `ReplicaSet`** | Atomic scheduling unit / replica maintainer | Never deploy naked Pods in prod — use Controllers |
| **`Deployment`** | Stateless microservices (`order-service`, FastAPI) | Set `maxUnavailable: 0, maxSurge: 1` for zero-downtime rolling updates |
| **`StatefulSet`** | Stateful databases/queues (Kafka, Qdrant, Postgres) | Stable DNS (`pod-0.svc`) + per-replica PVCs (`volumeClaimTemplates`) |
| **`DaemonSet`** | One pod per node (OTel collector, Fluent Bit, GPU exporter) | Tolerate node taints if monitoring control/GPU nodes |
| **`Job` / `CronJob`** | Batch ETL, DB migrations, scheduled cleanup | Set `backoffLimit`, `activeDeadlineSeconds`, `concurrencyPolicy: Forbid` |
| **`ConfigMap` / `Secret`** | Non-sensitive config vs Base64-encoded secrets | **Base64 ≠ encryption!** Enable KMS envelope encryption on `etcd` + ESO/OpenBao! |
| **`PV` / `PVC` / `StorageClass`** | Persistent block/file storage (`gp3` CSI driver) | Always set `volumeBindingMode: WaitForFirstConsumer` for AZ alignment |
| **`Gateway` / `HTTPRoute`** | **Gateway API `v1`** L7 TLS/path/header/canary routing | Supersedes classic `Ingress` & retired **`kubernetes/ingress-nginx`** |

### Health Probe Separation (Prevents Cascading Restarts!)

1. **`startupProbe`:** Gives slow Spring Boot JVMs up to `60s` (`failureThreshold: 30 × periodSeconds: 2`) to initialize without `livenessProbe` killing the container mid-boot!
2. **`readinessProbe`:** Checks *can this pod accept traffic right now?* (May verify DB/cache connectivity.) Failure removes the pod from Service `EndpointSlice` cleanly—**zero pod restart!**
3. **`livenessProbe`:** Checks *is the process deadlocked?* **Strictly process-local!** Never check external databases inside `livenessProbe`, or a 10-second DB blip kills every app pod simultaneously!

> [!WARNING]
> **Why `kubernetes/ingress-nginx` Was Retired (March 2026):** The upstream community archived `kubernetes/ingress-nginx` in **March 2026** with no further security patches. Standardize all new clusters on **Gateway API `v1`** (Envoy Gateway, Cilium Gateway, or AWS Load Balancer Controller).
