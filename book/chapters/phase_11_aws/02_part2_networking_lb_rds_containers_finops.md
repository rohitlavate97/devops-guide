# Phase 11 (Part 2) — VPC Networking, Load Balancers, RDS, Containers & FinOps

## 11.3 Multi-Tier VPC Topology, Security Groups vs. NACLs

```mermaid
flowchart TB
    USR["Internet Users"] --> R53["Route 53 (DNS + Health Checks)"]
    R53 --> WAF["AWS WAF + ALB (Public Subnets, TLS 1.3, drop_invalid_header_fields)"]
    WAF --> APP["ECS Fargate / EKS / ASG (Private App Subnets, AZ-a & AZ-b)"]
    APP --> RDS[("RDS PostgreSQL 18 Multi-AZ (Private Data Subnets, No Public IP)")]
    APP -- "FREE Gateway Endpoint" --> S3[("Amazon S3 (Artifacts / Backups / DVC)")]
    APP -- "Outbound Only" --> NAT["NAT Gateway (Public Subnet -> IGW)"]
```

- **Three Subnet Tiers per AZ:**
  - **Public (`/24`):** ALB, NLB, NAT Gateways only — **zero databases or app servers!**
  - **Private App (`/20`):** EKS pods (AWS VPC CNI assigns real VPC IPs — `/24` exhausts fast!), ECS tasks, EC2 ASGs.
  - **Private Data (`/24`):** RDS PostgreSQL 18 Multi-AZ, ElastiCache Redis/Valkey, MSK/Kafka — isolated route table with zero internet route!
- **Security Groups vs. NACLs:**

| Control | **Security Groups (SGs)** | **Network ACLs (NACLs)** |
| :--- | :--- | :--- |
| **Scope** | Attached to ENIs (instance/pod/ALB/RDS) | Attached to entire subnets |
| **Statefulness** | **Stateful** (return traffic auto-allowed) | **Stateless** (must allow ephemeral ports `1024–65535`!) |
| **Rule Logic** | Allow-only; reference other SG IDs (`sg-app -> sg-rds:5432`) | Allow + explicit **Deny** (e.g., emergency IP block) |

## 11.4 Load Balancing, Auto Scaling, RDS & Compute Choices

- **ALB (Layer 7) vs. NLB (Layer 4):** Use **ALB** for HTTP/HTTPS/gRPC routing, WAF integration, TLS 1.3 termination, and **`drop_invalid_header_fields = true`** (blocks HTTP request smuggling!). Use **NLB** for ultra-low-latency TCP/UDP, static Elastic IPs, and TLS passthrough.
- **RDS PostgreSQL 18 Multi-AZ:** Synchronous standby in second AZ (`< 60s` automatic failover), **`storage_encrypted = true`**, **`publicly_accessible = false`**, **`deletion_protection = true`**, 14-day automated backups, **`manage_master_user_password = true`**, and **PgBouncer/RDS Proxy** ahead of spiky serverless/microservice pools!
- **Route 53 & CloudWatch:** Alias records (`A`/`AAAA`) point cleanly to ALBs at zero DNS query fee; pair CloudWatch alarms/logs/metrics with Phase 14's Prometheus/Grafana/OTel stack.
- **ECS Fargate vs. EKS vs. EC2 ASG:**

| Platform | Ops Complexity | Best Fit |
| :--- | :--- | :--- |
| **ECS on Fargate** | **Lowest** (zero node patching) | Small/medium AWS-native teams running 2–30 microservices |
| **Amazon EKS** | Higher (upgrades, CNI, add-ons) | Multi-service orgs, GPU LLM pools (`vLLM`), Helm/Argo CD/Kyverno ecosystems |
| **EC2 Auto Scaling Group** | Medium | Legacy JVM VMs, custom kernel tuning, specialized licensing |

## 11.5 AWS FinOps Levers & Troubleshooting Playbook

- **#1 Hidden Bill Killer — NAT Gateway Per-GB Data Fees:** Pods pulling ECR images, DVC datasets, or backups through NAT pay **`~$0.045/GB`**. Attach a **FREE S3 Gateway Endpoint** immediately (and DynamoDB Gateway Endpoint) to keep traffic inside AWS's backbone at **$0/GB**!
- **Compute Right-Sizing:** Migrate stateless Java/Python services to **Graviton (`m8g`/`c8g`/`db.t4g`)**; use **Savings Plans** for steady baseline and **Spot Instances** for fault-tolerant batch/CI/stateless workers.

| Symptom | Root Cause | Diagnostic Step | Fix |
| :--- | :--- | :--- | :--- |
| **ALB `502 Bad Gateway`** | App listening on `127.0.0.1` instead of `0.0.0.0`, or SG blocking port | Check Target Group health + app logs | Bind `0.0.0.0:8081`; allow `sg-alb -> sg-app:8081` |
| **ALB `504 Gateway Timeout`** | Slow downstream DB/LLM exceeding ALB `idle_timeout` (`60s` default) | Check TargetResponseTime metric + traces | Stream SSE tokens, raise idle timeout, fix slow query |
| **Private EC2 cannot pull S3/apt** | Missing NAT route or S3 Gateway Endpoint | `vpc-reachability-analyzer` + route table | Add `0.0.0.0/0 -> nat-gw` and S3 Gateway Endpoint |
| **Spike in NAT Gateway bill** | Large S3/ECR traffic traversing NAT | VPC Flow Logs top talkers | Attach S3 Gateway Endpoint; evaluate ECR VPC endpoints |
| **`AccessDenied` despite Allow policy** | Explicit Deny, SCP, Permission Boundary, or missing KMS grant | CloudTrail event + IAM Policy Simulator | Check all 6 IAM evaluation layers + KMS key policy |
