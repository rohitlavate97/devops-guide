# Phase 10 (Part 3) — Industry Project 10: Reusable AWS Terraform Modules

> **Project Directory:** `projects/phase-10-terraform-aws/`  
> **Architecture:** `envs/prod/main.tf` (S3 backend + `encrypt = true` + **`use_lockfile = true`**) → `modules/vpc` (`10.20.0.0/16` split into public `/24`, private app/EKS `/20`, private data `/24` via `cidrsubnet`) + `modules/secure_s3` (KMS key rotation, versioning, public-access block, `prevent_destroy`).

```mermaid
flowchart TB
    CI["GitHub Actions (Phase 07 OIDC: plan PR / env-approved apply)"] --> PROD["envs/prod/main.tf (AWS Provider v6)"]
    PROD --> BE["S3 Backend (encrypt=true + use_lockfile=true .tflock)"]
    PROD --> VPC["modules/vpc (10.20.0.0/16 -> public /24, app /20, data /24)"]
    PROD --> KMS["aws_kms_key (enable_key_rotation=true)"]
    PROD --> S3["modules/secure_s3 (public blocked, versioning, KMS)"]
    VPC -. "Zero-cost mocked tests" .-> TST["modules/vpc/tests/vpc.tftest.hcl"]
```

- **Important `cidrsubnet` Note:** `cidrsubnet("10.20.0.0/16", 4, 1)` = **`10.20.16.0/20`**, `cidrsubnet("10.20.0.0/16", 8, 64)` = **`10.20.64.0/24`** — exact match with Phase 02's non-overlapping plan!
- **Run Check:** `python3 scripts/validate_tf_repo.py && python3 -m unittest discover -s tests -v`. With Terraform >= 1.10 installed: `terraform -chdir=modules/vpc init -backend=false && terraform -chdir=modules/vpc test`.
