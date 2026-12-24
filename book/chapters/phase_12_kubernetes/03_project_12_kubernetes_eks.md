# Phase 12 (Part 3) — Industry Project 12: Spring Boot Microservices on Amazon EKS (`projects/phase-12-kubernetes-eks/`)

```mermaid
flowchart LR
    GW["Gateway API (HTTPRoute / TLS 1.3)"] --> SVC["ClusterIP Service (order-service:8081)"]
    SVC --> DEP["Deployment (non-root 10001, readOnlyRootFS, drop ALL, startup/readiness/liveness)"]
    HPA["HPA (2..10 replicas)"] -.-> DEP
    PDB["PDB (minAvailable: 1)"] -.-> DEP
    NP["NetworkPolicy (default-deny + allow GW & PG/Kafka)"] --- DEP
    DEP --> RDS["RDS PG18 Multi-AZ (EKS Pod Identity)"]
```

- **Helm Chart (`charts/order-service/`):** `Chart.yaml`, `values.yaml`, `templates/{deployment,service,hpa,pdb,networkpolicy,httproute,serviceaccount}.yaml` — compliant with **PSS `restricted`**, **Gateway API** (zero retired `ingress-nginx` annotations!), and **Kubernetes `1.38` / EKS `1.37`**.
- **Run Check:** `python scripts/validate_k8s_chart.py`; on a live cluster with Helm 4: `helm lint charts/order-service && helm template order-service charts/order-service`.
