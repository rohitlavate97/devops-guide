# Phase 10 (Part 2) — Testing, Security, Policy Checks & CI/CD Integration

## 10.3 `terraform test` (`.tftest.hcl`), Security & CI/CD (Topics 18–20)

- **Native Testing (`terraform test`):** Write `tests/*.tftest.hcl` using `command = plan` and **`mock_provider "aws" {}`** to assert CIDR layouts, encryption flags, tags, and variable validations in milliseconds with **zero AWS bill**!
- **Policy & Security Scanners:** Run **`checkov`** or **`trivy config .`** in every PR (blocking `0.0.0.0/0` SSH ingress, unencrypted S3/EBS, missing public-access blocks, overly broad `*` IAM policies!).
- **CI/CD Integration (links Phase 07!):**
  - PRs assume a **read-only plan IAM role** via GitHub **OIDC** and post the plan diff.
  - Merges to `main` require a **GitHub Environment approval** before assuming the **apply role**, running with `concurrency: { cancel-in-progress: false }`!
- **Terraform vs. OpenTofu vs. CloudFormation vs. AWS CDK:**
  - **Terraform / OpenTofu:** multi-cloud standard, massive module ecosystem (check BSL vs MPL-2.0 licensing!).
  - **AWS CloudFormation / CDK:** AWS-native, zero separate state bucket needed (CDK uses TypeScript/Python loops/types).
