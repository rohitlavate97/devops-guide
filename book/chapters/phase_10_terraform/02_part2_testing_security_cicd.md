# Phase 10 (Part 2) — Lifecycle, Imports, Testing, Security & IaC CI/CD

## 10.4 Lifecycle Safety, Importing Existing Cloud Resources & Drift

- **`lifecycle` Meta-Arguments:**
  - `create_before_destroy = true` — essential on Security Groups/Launch Templates attached to live ALBs/ASGs so replacements never cause downtime!
  - `prevent_destroy = true` — blocks accidental deletion of **RDS**, **KMS keys**, **S3 backup buckets**, and **EKS clusters** during refactors.
  - `ignore_changes = [desired_count]` — prevents Terraform from reverting HPA/ASG/Argo CD dynamic replica scaling!
- **Importing Legacy Resources (`import {}` block):** Prefer declarative `import { to = aws_s3_bucket.logs; id = "my-bucket" }` blocks + `terraform plan -generate-config-out=generated.tf` over imperative `terraform import` CLI commands so imports are PR-reviewed and repeatable!
- **Refactoring Without Destruction (`moved {}`):** Renaming a module or converting `count` → `for_each`? Add a `moved { from = ...; to = ... }` block so Terraform renames state addresses *in place* with zero resource replacement!
- **Drift Detection:** Run a scheduled read-only **`terraform plan -detailed-exitcode`** CI job nightly (`exit 2` = drift detected!) to catch manual AWS console edits immediately.

## 10.5 Native Testing (`terraform test`), Security Scanning & CI/CD

1. **Native Unit/Mock Tests (`*.tftest.hcl`):** Introduced in Terraform 1.6+, **`terraform test`** with `mock_provider "aws" {}` validates CIDR calculations, tag defaults, encryption flags, and invalid-input rejections **in milliseconds with zero AWS credentials or cloud spend!**
2. **Static Security Policy Gates:** Run **`checkov`** and **`trivy config`** on every PR to catch public S3 buckets, unencrypted EBS/RDS, `0.0.0.0/0` SSH ingress, and missing KMS key rotation *before* merge!
3. **Keyless CI/CD Workflow (Phase 07):**
   - **On PR:** `fmt -check` → `validate` → `test` → `checkov`/`trivy config` → read-only **`plan`** posted as PR comment (using dedicated read-only OIDC role!).
   - **On merge to `main`:** Acquire protected GitHub `production` environment approval → assume apply OIDC role → **`apply tfplan`** (never re-run unreviewed plan at apply time!).
4. **Never commit secrets or `.tfstate`:** Add `*.tfstate*`, `*.tfvars` (with secrets), and `.terraform/` to `.gitignore`; manage RDS passwords with **`manage_master_user_password = true`** (Secrets Manager) rather than hardcoded strings in state!

## 10.6 Trade-Off Analysis & Production Troubleshooting

| Tool | Language | State Engine | Strength | Trade-Off |
| :--- | :--- | :--- | :--- | :--- |
| **Terraform `>=1.10`** | HCL | S3 `.tflock` / HCP | Largest provider ecosystem & hiring pool | BSL license for commercial SaaS forks |
| **OpenTofu** | HCL (drop-in) | S3 `.tflock` + **state encryption!** | CNCF/Linux Foundation OSS + native state encryption | Slight lag on newest vendor-only features |
| **AWS CDK** | TS / Python / Java | CloudFormation | Native loops, unit tests, L3 constructs | AWS-only; CloudFormation stack rollbacks |
| **Pulumi** | TS / Python / Go | Pulumi Cloud / S3 | Real programming language & IDE ergonomics | Smaller ops talent pool than HCL |

| Failure Symptom | Likely Root Cause | Diagnostic / Recovery Command | Prevention |
| :--- | :--- | :--- | :--- |
| **`Error acquiring the state lock`** | Crashed prior CI run left stale `.tflock` | Verify no active run first, then `terraform force-unlock <LOCK_ID>` | Always run Terraform inside CI with timeouts + cancel guards |
| **Unexpected destroy/replace in `plan`** | Changed `count` list index or renamed resource without `moved` | Read `# forces replacement` line in `plan` carefully! | Use `for_each`, `moved {}`, and `prevent_destroy = true` |
| **Provider checksum mismatch** | Missing or outdated `.terraform.lock.hcl` | `terraform providers lock -platform=linux_amd64 -platform=linux_arm64` | Commit `.terraform.lock.hcl` in Git |
| **Partial apply / corrupted remote state** | Timeout or IAM revoked mid-apply | Inspect S3 bucket version history + `terraform state list` | Enable S3 Versioning + Object Lock on state bucket |
| **`403 AccessDenied` on backend** | OIDC role missing `s3:PutObject`/`DeleteObject` for `.tflock` | Check CloudTrail `AccessDenied` event details | Scope backend IAM policy to exact state prefix + `.tflock` |
