# Phase 10 — Terraform and Infrastructure as Code

> **Verified Phase 10 Baseline (December 2026):**  
> **Engine:** **Terraform `>= 1.10.0`** (compatible with **OpenTofu**) — **S3 native state locking (`use_lockfile = true`)**, **no DynamoDB table required!**  
> **AWS Provider:** **`~> 6.0`** (per-resource `region` attribute + `@<regionID>` import suffixes!)  
> **Companion Project:** `projects/phase-10-terraform-aws/` — *Reusable AWS Terraform Modules + `.tftest.hcl` + Security Policy Checks*

---

## 10.1 IaC Fundamentals & Terraform Architecture (Topics 1–10)

**Terraform** (and its CNCF/open-source fork **OpenTofu**) provisions cloud resources declaratively from HCL (`.tf`) files. Core builds a **dependency DAG** from resource references, refreshes current state against cloud APIs via **gRPC provider plugins**, computes a minimal diff (**`plan`**), and executes parallel API mutations (**`apply`**).

```mermaid
flowchart LR
    HCL["HCL Modules (.tf) + tfvars"] --> CORE["Terraform Core (DAG Planner)"]
    ST["Remote State (S3 + encrypt + use_lockfile=true .tflock)"] <--> CORE
    CORE -- "gRPC" --> PRV["AWS Provider v6 Plugin"]
    PRV --> AWS["AWS Cloud APIs (VPC / Subnets / SGs / S3 / KMS / EKS)"]
```

- **Key HCL Building Blocks:** `provider` (API auth/defaults), `resource` (managed object), `data` (read-only lookup), `variable` (typed + `validation {}`), `output` (exports), `locals` (DRY expressions), expressions (`for`, `for_each` over maps — **prefer `for_each` over `count` so removing item 0 doesn't destroy items 1..N!**), and built-in functions (`cidrsubnet()`, `merge()`, `try()`).

## 10.2 Modules, State, Locking, Workspaces, Lifecycle & Imports (Topics 11–17)

- **State & Locking (2026 Standard):**
  - Store state remotely in **versioned, KMS-encrypted, public-access-blocked S3**.
  - Set **`use_lockfile = true`** (Terraform `>= 1.10.0` / OpenTofu) to lock natively via `.tflock` S3 conditional writes — **retiring legacy DynamoDB lock tables!**
  - **Zero secrets in state:** remember regular `output`/`resource` attributes persist in plaintext inside `terraform.tfstate` (even if marked `sensitive = true`!). Use **ephemeral resources** (Terraform 1.10+) or reference secret ARNs instead!
- **Workspaces vs. Directory-per-Environment:** CLI workspaces share one backend/config and make cross-env accidents easier—**enterprises prefer separate directories (`envs/dev`, `envs/staging`, `envs/prod`) with separate state keys & AWS accounts** for strict blast-radius isolation!
- **Lifecycle Meta-Arguments:** `prevent_destroy = true` (prod RDS/S3/KMS!), `create_before_destroy = true` (zero-downtime SG/launch-template swap), `ignore_changes = [desired_count]` (HPA/ASG owns replica count!), `replace_triggered_by`.
- **Declarative Imports:** Use **`import {}` blocks** (with `terraform plan -generate-config-out=generated.tf`!) instead of imperative `terraform import` CLI calls so imports undergo PR review!
