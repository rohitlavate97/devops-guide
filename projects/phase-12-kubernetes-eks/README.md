# NexusFlow Order Service — EKS 1.37 / Kubernetes 1.38 Helm Chart (Phase 12)

Implements **PSS `restricted`**, **Gateway API `HTTPRoute`** (replacing retired `ingress-nginx`), `automountServiceAccountToken: false`, `ndots: 2`, `startup`/`readiness`/`liveness` probes, `HPA`, `PDB`, `topologySpreadConstraints`, and default-deny `NetworkPolicy`.

```bash
python scripts/validate_k8s_chart.py
# With Helm 4 installed:
helm lint charts/order-service && helm template order-service charts/order-service
```
