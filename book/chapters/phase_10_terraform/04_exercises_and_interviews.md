# Phase 10 (Part 4) — Exercises and Interview Preparation

## 10.4 Practical Exercises (Section H)
- **Beginner:** (1) Compute 6 non-overlapping subnets using `terraform console` + `cidrsubnet()`; (2) compare `count` vs `for_each`; (3) add a variable `validation {}` rejecting non-RFC-1918 CIDRs; (4) run `terraform fmt -check -recursive`.
- **Intermediate:** (5) Run `terraform test` on `modules/vpc/tests/vpc.tftest.hcl` using `mock_provider "aws"`; (6) add a `modules/security_group` module with zero `0.0.0.0/0` SSH; (7) write a declarative `import {}` block with `-generate-config-out`; (8) scan with `checkov -d .` or `trivy config .`.
- **Advanced:** (9) Bootstrap the encrypted versioned S3 state bucket with `use_lockfile = true`; (10) migrate a legacy DynamoDB-locked backend to native S3 `.tflock`; (11) add an AWS Provider v6 inline multi-region replica bucket (`region = "us-west-2"`); (12) wire Phase 07's `06-terraform-cicd.yml` with OIDC plan/apply roles.

## 10.5 Interview Preparation (Section I)
1. **Why prefer `for_each` over `count`?** Removing index `0` in a `count`-indexed list shifts indices `1..N`, causing Terraform to **destroy and recreate** unrelated live resources! `for_each` keys resources stably by name/map key.
2. **How did S3 state locking change in Terraform 1.10+ / OpenTofu?** Setting **`use_lockfile = true`** uses native S3 `.tflock` conditional writes—eliminating the DynamoDB lock table entirely!
3. **Why avoid storing secrets in `terraform.tfstate`?** State persists attributes in plaintext even with `sensitive = true`. Encrypt the backend with KMS, restrict IAM access strictly, and use **ephemeral resources** (1.10+) or external secret ARNs!
4. **Workspaces vs. Directory-per-Environment?** Separate dirs (`envs/dev`, `envs/prod`) + separate AWS accounts/backends minimize blast radius far more safely than sharing one config across CLI workspaces.
5. **What changed in AWS Provider v6?** Resources accept an inline top-level **`region`** argument (eliminating alias boilerplate for multi-region stacks!) and `@<regionID>` import suffixes.
6. **What happens if a CI job gets killed mid-`terraform apply`?** State stays locked (`.tflock`) and resources may be half-created—prevent via `cancel-in-progress: false`! Recover by verifying cloud reality before carefully running `terraform force-unlock <LOCK_ID>`.
