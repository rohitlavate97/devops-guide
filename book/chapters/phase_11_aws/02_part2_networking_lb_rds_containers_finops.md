# Phase 11 (Part 2) — VPC, Load Balancing, RDS, Containers, Serverless, Security & FinOps

## 11.3 VPC Networking, ALB/NLB, ASG & Route 53 (Topics 8–17, 19)

```mermaid
flowchart TB
    USR["Global Users"] --> R53["Route 53 (DNS + Health Checks)"]
    R53 --> ALB["ALB (L7 HTTPS/TLS 1.3 + WAF) — Public Subnets (/24 x2 AZs)"]
    IGW["Internet Gateway"] <--> ALB
    ALB --> APP["ASG / ECS Fargate / EKS (Private App Subnets /20 x2 AZs)"]
    APP --> RDS["RDS PostgreSQL 18 Multi-AZ (Private Data /24 x2 AZs)"]
    APP --> NAT["NAT Gateway (outbound only — S3/ECR use FREE Gateway/Interface Endpoints!)"]
    NAT --> IGW
```

- **Security Groups vs. NACLs:** **SGs** = **stateful** instance/ENI-level allow rules (only `Allow`). **NACLs** = **stateless** subnet-level `Allow` + `Deny` (must allow ephemeral return ports `1024–65535`!).
- **ALB (L7)** (HTTPS/HTTP/2, path/host routing, WAF, OIDC auth) vs. **NLB (L4)** (ultra-low latency, static Elastic IPs, TCP/UDP/TLS passthrough, millions of RPS).
- **Route 53:** Alias records support **zone apex** (`nexusflow.example` — impossible with `CNAME`!), latency/failover routing, and health checks.

## 11.4 RDS, CloudWatch, ECR, ECS, EKS, Lambda, KMS & Secrets Manager (Topics 18, 20–26)

- **RDS Multi-AZ** (synchronous standby failover < 60–120s) + automated backups + Read Replicas for read scaling + RDS Proxy for serverless Lambda connection pooling!
- **CloudWatch:** logs, alarms, dashboards, Container Insights (paired with Prometheus/Grafana/OTel in Phase 14!).
- **ECR:** private OCI registry with scan-on-push, immutable tags, lifecycle pruning.
- **ECS (Fargate)** *(lowest ops overhead for microservices!)* vs. **EKS** *(full Kubernetes portability, Helm, GitOps, GPU operators — Phase 12!)* vs. **Lambda** *(event-driven glue, bursty cron, webhooks — watch cold starts & VPC limits!)*.
- **KMS** (CMK key rotation, envelope encryption) & **Secrets Manager** (automatic rotation vs SSM Parameter Store `SecureString` free tier!).

## 11.5 High Availability & AWS Cost Optimization (Topics 27–28)

1. **Right-size & Graviton (`arm64`):** migrate stateless Java/Python/Nginx containers to `t4g`/`m7g`/`c7g`.
2. **Savings Plans / Reserved Instances:** commit steady baseline compute (save ~30–50%); use **Spot** for fault-tolerant batch/CI/stateless workers.
3. **VPC Gateway Endpoints for S3 & DynamoDB (FREE!):** stop paying NAT Gateway `$0.045/GB` data-processing fees for S3 pulls/backups!
4. **Budget Alerts & Cost Anomaly Detection** + strict resource tagging (`Environment`, `Project`, `CostCenter`).
5. **EBS `gp2 → gp3`**, delete unattached EBS volumes, orphaned Elastic IPs, and idle NAT Gateways in non-prod!
