# Phase 11 — AWS Cloud Engineering

> **Verified Phase 11 Baseline (December 2026):**  
> **IaC & Provider:** Terraform `>= 1.10.0`, AWS Provider `~> 6.0`  
> **Security Baseline:** IMDSv2 required, **TLS 1.3** ALB policy (`ELBSecurityPolicy-TLS13-1-2-2021-06`), **S3 Gateway Endpoint**, Secrets Manager managed RDS credentials (`manage_master_user_password = true`), confused-deputy IAM conditions  
> **Companion Project:** `projects/phase-11-aws-ha-fullstack/`

---

## 11.1 AWS Global Infrastructure, Shared Responsibility & IAM Security

### A. Regions, Availability Zones & Fault Isolation

AWS isolates failure domains across **Regions** (independent geographic clusters), **Availability Zones (AZs)** (1+ physically separated data centers with independent power, cooling, and redundant fiber `< 2 ms` apart), and **Edge Locations** (CloudFront/Route 53 PoPs). **Designing for Multi-AZ** survives a data-center outage automatically; **Multi-Region** (Phase 20) survives a regional catastrophe.

### B. IAM Policy Evaluation & High-Risk Gotchas

Every AWS API call passes through a strict evaluation order: **Explicit `Deny` ALWAYS wins** → Organizations SCPs → Resource-based policies → IAM Permission Boundaries → Session Policies → Identity-based `Allow` (default = implicit `Deny`!).

**Six Production IAM Rules Engineers Frequently Get Wrong:**
1. **Zero long-lived static access keys:** Use **OIDC federation** (GitHub Actions, Phase 07), **EKS Pod Identity** (Phase 12), or EC2/ECS **IAM Roles**.
2. **Confused-deputy protection:** Service trust policies (e.g., ECS, Glue, CloudTrail, Lambda) MUST constrain **`aws:SourceAccount`** and (where available) **`aws:SourceArn`**!
3. **`iam:PassRole` scoping:** Never grant `iam:PassRole` on `Resource: "*"` — scope strictly to target role ARNs + `iam:PassedToService` condition!
4. **Condition operator trap (`ForAllValues`):** `ForAllValues:*` evaluates to **`true` on an empty/missing context key**! Always pair with `"Null": { "key": "false" }`.
5. **1-hour STS role-chaining limit:** Chaining `AssumeRole` → `AssumeRole` caps session duration at **1 hour** maximum regardless of role `MaxSessionDuration`.
6. **Mandatory live validation:** Offline JSON syntax checks do **NOT** prove semantic correctness — always run **`aws accessanalyzer validate-policy`** in CI/staging before applying IAM policies!

> [!WARNING]
> **IMDSv2 Enforcement:** Always configure EC2 Launch Templates with `http_tokens = "required"` and `http_put_response_hop_limit = 1` (or `2` only if host-bridged containers genuinely require it). Legacy IMDSv1 allows a single SSRF vulnerability inside a web app to steal EC2 instance IAM credentials with a plain `GET http://169.254.169.254/...`!

## 11.2 Compute (EC2/AMIs/Lambda) & Storage (EBS/S3/KMS)

| Service | Primary Role in NexusFlow | Key Engineering Decision |
| :--- | :--- | :--- |
| **EC2 (`m8g`/`c8g` Graviton)** | EKS worker nodes, Kafka/Redis hosts, bastions | Graviton Arm64 typically delivers **20–40% better price-performance** than x86 |
| **Golden AMIs** | Immutable pre-hardened OS baselines | Bake Ubuntu 26.04/24.04 CIS controls + CloudWatch/OTel agent via Packer/Image Builder |
| **EBS (`gp3`)** | Persistent volumes for EC2/RDS/EKS PVCs | Default to **`gp3`** (cheaper + decoupled IOPS/throughput vs legacy `gp2`); **encrypt with KMS** |
| **S3** | Artifacts, DVC datasets, ML models, backups, logs | Block Public Access, enable Versioning + **Object Lock (WORM)** for backups, lifecycle to IA/Glacier |
| **AWS Lambda** | Event-driven glue (S3 resize, DLQ alerts, cleanup) | Best for bursty `< 15 min` tasks; avoid Lambda for steady high-RPS APIs or giant GPU LLMs |
| **KMS & Secrets Manager** | Envelope encryption + automatic credential rotation | Enable annual KMS key rotation; pair RDS with `manage_master_user_password = true` |
