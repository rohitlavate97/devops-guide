# Phase 10 — Terraform and Infrastructure as Code

> **Verified Phase 10 Baseline (December 2026):**  
> **Terraform / OpenTofu:** Terraform **`>= 1.10.0`** (native S3 lockfile **`use_lockfile = true`** — DynamoDB lock tables are no longer required!) | OpenTofu compatible  
> **AWS Provider:** **`hashicorp/aws ~> 6.0`** (multi-region inline `region` attribute + `@<regionID>` import IDs)  
> **Companion Project:** `projects/phase-10-terraform-aws/`

---

## 10.1 Fundamentals: Declarative IaC, Terraform Graph & Execution Lifecycle

Click-ops consoles and ad-hoc shell scripts cause **configuration drift**, unreviewable production mutations, and unreproducible DR environments. **Terraform** solves this by treating cloud infrastructure as **declarative, versioned, graph-ordered desired state**:

1. **Declarative HCL (`*.tf`):** You describe *what* infrastructure must exist, not procedural *create-then-wait* steps.
2. **Providers (`hashicorp/aws`):** gRPC plugin binaries translating HCL resource blocks into cloud API calls (CRUD). Always commit **`.terraform.lock.hcl`** so teammates and CI resolve identical provider binaries!
3. **Dependency DAG & Parallelism:** Terraform builds a Directed Acyclic Graph from implicit references (`aws_vpc.main.id` → `aws_subnet.app.vpc_id`). Independent resources create concurrently (`-parallelism=10` default).
4. **Core Lifecycle:** `terraform init` (download providers + configure backend) → `fmt -check` / `validate` → `plan -out=tfplan` (read-only diff against state + live API) → peer PR review → `apply tfplan` (exact approved diff!).

```mermaid
flowchart TB
    HCL["HCL Modules + Root Env (*.tf, .terraform.lock.hcl)"] --> INIT["terraform init (Providers + S3 Backend)"]
    INIT --> PLAN["terraform plan -out=tfplan (DAG Diff vs Remote State)"]
    PLAN --> GATE["PR Review + Checkov / Trivy Config + Conftest"]
    GATE --> APPLY["terraform apply tfplan (Acquires S3 .tflock Lock)"]
    APPLY --> STATE[("Encrypted S3 Remote State + Versioning + .tflock")]
    APPLY --> AWS["AWS API (VPC, Subnets, KMS, S3, EKS, RDS)"]
```

## 10.2 Core Language Building Blocks & Reusable Modules

| Construct | Role | Production Rule |
| :--- | :--- | :--- |
| **`resource`** | Managed cloud object created/updated/destroyed | Protect stateful resources with `lifecycle { prevent_destroy = true }` |
| **`data`** | Read-only lookup of existing infra/AMIs/caller identity | Prefer `data.aws_caller_identity.current` over hardcoded account IDs |
| **`variable`** | Typed input parameter with `validation {}` | Always type strictly (`string`, `list(string)`, `object(...)`); mark secrets `sensitive = true` *(note: still stored in state!)* |
| **`locals`** | Computed expressions & shared naming/tag maps | Eliminate copy-pasted string interpolation |
| **`output`** | Exported values across root stacks or tests | Expose IDs/ARNs needed by downstream layers (`vpc_id`, `subnet_ids`) |
| **Expressions & Functions** | `for_each`, `merge`, `cidrsubnet`, `coalesce`, `try` | **Prefer `for_each` over `count` for named lists** — removing index `0` in `count` destroys and recreates every subsequent resource! |
| **Modules (`modules/*`)** | Reusable, opinionated infrastructure blueprints | Pin external registry modules to exact versions/SHAs; keep root envs thin |

## 10.3 State Files, Native S3 Locking & Multi-Environment Isolation

**`terraform.tfstate` is the heart — and top security risk — of Terraform:** it maps HCL addresses to real cloud IDs **and stores sensitive attributes (passwords, private keys, tokens) in plaintext JSON!**

> [!IMPORTANT]
> **Terraform `>= 1.10.0` Native S3 Locking (`use_lockfile = true`):** Older tutorials create a separate DynamoDB table just for Terraform state locking. Terraform 1.10+ (and OpenTofu) uses S3 **conditional writes (`If-None-Match`)** to write a `.tflock` lock object atomically inside the state bucket itself—eliminating DynamoDB cost, IAM permissions, and bootstrap complexity!

> [!NOTE]
> **AWS Provider `v6` Breaking Shift (`~> 6.0`):** Resources can now declare an inline `region = "us-west-2"` argument inside a single AWS provider configuration, reducing multi-region `provider` alias boilerplate. Imports also accept `@<regionID>` suffixes where needed.

### Workspaces vs. Directory-Per-Environment

| Approach | Blast Radius | Backend Isolation | Enterprise Recommendation |
| :--- | :--- | :--- | :--- |
| **CLI Workspaces (`default`, `staging`, `prod`)** | Shared backend bucket/key structure; easy to run `apply` in wrong workspace | Weak IAM boundary | Good for ephemeral PR preview envs only |
| **Directory-Per-Environment (`envs/{dev,staging,prod}/`)** | Explicit separate state keys & AWS accounts | **Strong IAM boundary** (CI for `dev` cannot read `prod` state!) | **Standard for production enterprises** |
