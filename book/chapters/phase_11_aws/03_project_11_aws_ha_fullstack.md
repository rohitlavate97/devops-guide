# Phase 11 (Part 3) — Industry Project 11: Highly Available Full-Stack App on AWS

> **Project Directory:** `projects/phase-11-aws-ha-fullstack/`  
> **Builds On:** Phase 10 VPC/S3 modules (`10.20.0.0/16`) + Phase 09 hardened container images  
> **Policy Validation Notice:** *Sample IAM policies included in this project were **NOT** validated with AWS IAM Access Analyzer `validate-policy` (no live AWS credentials in this environment) — run `aws accessanalyzer validate-policy` and manually review before attaching to any AWS account!*

- **Components:** `iam/ecs-task-execution-trust.json` (confused-deputy protected with `aws:SourceAccount`!), `iam/app-secrets-policy.json` (least-privilege Secrets Manager ARNs, zero `*:*` or `iam:PassRole *`), `terraform/ha_stack.tf` (ALB HTTPS/443, ECS Fargate private subnets, RDS PostgreSQL Multi-AZ KMS-encrypted, **free S3 VPC Gateway Endpoint** cutting NAT fees, IMDSv2 / deletion protection), `scripts/validate_aws_project.py`, `tests/test_aws_project.py`.
- **Execution:** `terraform init && terraform plan` inside a sandbox AWS account after validating IAM policies via Access Analyzer (`aws accessanalyzer validate-policy --policy-type IDENTITY_POLICY --policy-document file://...`).
