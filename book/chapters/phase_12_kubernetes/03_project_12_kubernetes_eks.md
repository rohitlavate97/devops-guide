# Phase 12 (Part 3) — Industry Project 12: Production Spring Boot on Amazon EKS

```mermaid
flowchart TB
    GW["Gateway API v1 (HTTPRoute / TLS 1.3)"] --> SVC["ClusterIP Service (order-service:8081)"]
    SVC --> DEP["Deployment (UID 10001, readOnlyRootFS, drop ALL, 3 probes, ndots:2)"]
    HPA["HPA (2..10 replicas @ 70% CPU)"] -.-> DEP
    PDB["PDB (minAvailable: 1)"] -.-> DEP
    NP["NetworkPolicy (default-deny Ingress + Egress)"] --- DEP
    DEP --> RDS["RDS PG18 Multi-AZ (EKS Pod Identity)"]
```

```text
projects/phase-12-kubernetes-eks/
├── charts/order-service/
│   ├── Chart.yaml
│   ├── values.yaml                        # PSS restricted defaults, HPA, PDB, Gateway API
│   └── templates/
│       ├── deployment.yaml                # 3 probes, maxUnavailable: 0, ndots: 2, zone spread
│       ├── service.yaml
│       ├── serviceaccount.yaml
│       ├── hpa.yaml
│       ├── pdb.yaml
│       ├── networkpolicy.yaml             # Default-deny Ingress + Egress
│       └── httproute.yaml                 # Gateway API v1 HTTPRoute (zero ingress-nginx!)
├── scripts/validate_k8s_chart.py          # Offline chart policy validator
└── tests/test_k8s_chart.py                # Automated unit test suite
```

## Key Helm Values (`charts/order-service/values.yaml`)

```yaml
replicaCount: 2
image:
  repository: ghcr.io/nexusflow/order-service
  tag: "sha-replace-me"
  digest: ""
  pullPolicy: IfNotPresent

gateway:
  enabled: true
  parentGatewayName: nexusflow-edge
  parentGatewayNamespace: gateway-system
  hostname: api.nexusflow.example
  pathPrefix: /api/v1/orders

resources:
  requests: { cpu: 250m, memory: 512Mi }
  limits: { memory: 768Mi }

podSecurityContext:
  runAsNonRoot: true
  runAsUser: 10001
  runAsGroup: 10001
  fsGroup: 10001
  seccompProfile: { type: RuntimeDefault }

containerSecurityContext:
  allowPrivilegeEscalation: false
  readOnlyRootFilesystem: true
  capabilities: { drop: ["ALL"] }
```

## Validation & Cluster Deployment Commands

```bash
# Offline policy validation & unit tests
python projects/phase-12-kubernetes-eks/scripts/validate_k8s_chart.py
python -m unittest discover -s projects/phase-12-kubernetes-eks/tests -v

# Live cluster with Helm 4
helm lint projects/phase-12-kubernetes-eks/charts/order-service
helm template order-service projects/phase-12-kubernetes-eks/charts/order-service | kubeconform -strict
helm upgrade --install order-service projects/phase-12-kubernetes-eks/charts/order-service -n nexusflow --create-namespace
```
