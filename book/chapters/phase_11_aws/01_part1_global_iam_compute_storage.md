# Phase 11 — AWS Cloud Engineering

> **Verified Phase 11 Baseline (December 2026):**  
> **IaC Integration:** Builds on Phase 10 (`Terraform >= 1.10.0`, AWS Provider `~> 6.0`, S3 `use_lockfile = true`)  
> **Reference Architecture:** Multi-AZ HA full-stack **NexusFlow** on AWS (`projects/phase-11-aws-ha-fullstack/`)

---

## 11.1 Cloud Fundamentals, Global Infra & IAM (Topics 1–3)

- **Shared Responsibility Model:** AWS secures security **of** the cloud (regions, AZs, hardware, hypervisors); you secure security **in** the cloud (IAM, SG/NACL, OS patching on EC2, encryption, data, app code).
- **AWS Global Infrastructure:** **Regions** (isolated geographic fault domains, data residency) → **Availability Zones (AZs)** (1+ physically separate data centers, low-latency fiber) → **Edge Locations** (CloudFront CDN, Route 53). Always deploy production across **≥ 2 AZs**!
- **IAM Least Privilege & Verified Gotchas:**
  - Never use the **root account** daily; lock with hardware MFA. Use **IAM Identity Center (SSO)** + **short-lived IAM Roles / OIDC** (zero long-lived access keys!).
  - **Policy evaluation:** explicit `Deny` ALWAYS overrides `Allow`. Same-account resource policies granting an IAM user ARN can bypass permissions boundaries.
  - **`ForAllValues` trap:** returns `true` on empty/missing keys (vacuous truth)—pair with `"Null": { "<key>": "false" }` on the exact same context key!
  - **`aws:TagKeys` Deny bypass:** case-sensitive! Use `ForAnyValue:StringEqualsIgnoreCase` in Denies.
  - **`iam:PassRole` escalation:** NEVER pair `iam:PassRole` on `Resource: "*"` with compute create/update—scope to exact role ARNs + `iam:PassedToService`.
  - **Confused-deputy defense:** Every AWS service trust policy (`ecs-tasks`, `lambda`, `cloudtrail`, etc.) should scope `aws:SourceAccount` and/or `aws:SourceArn`.
  - **STS role chaining:** maximum session duration is **1 hour**.
  - **Always validate** every IAM policy via **`aws accessanalyzer validate-policy`** before attaching!

## 11.2 Compute & Storage: EC2, AMIs, EBS & S3 (Topics 4–7)

- **EC2:** Enforce **IMDSv2 (`http_tokens = "required"`)** to block SSRF credential theft; choose **Graviton (`arm64`)** instances where compatible (~20% better price-performance!).
- **AMIs:** Bake hardened Golden AMIs with **Packer + Phase 05 Ansible** (zero boot-time drift!).
- **EBS:** Default to **`gp3`** (decoupled IOPS & throughput, cheaper than `gp2`!), always KMS-encrypted; use `io2` only for extreme mission-critical DB latency.
- **S3:** Block all public access, enable versioning + KMS (`SSE-KMS` with **Bucket Keys** cutting KMS API cost!), lifecycle transitions (`Standard` → `Standard-IA` → `Glacier IR`), and **S3 Object Lock (WORM)** for immutable Phase 04 backups!
