# NexusFlow AWS HA Full-Stack Blueprint — Phase 11 Project

> **IAM Validation Warning:** Sample IAM policies were **NOT** validated with AWS IAM Access Analyzer `validate-policy` (no live AWS credentials available). Always run:
> ```bash
> aws accessanalyzer validate-policy --policy-type IDENTITY_POLICY --policy-document file://iam/app-secrets-policy.json
> aws accessanalyzer validate-policy --policy-type TRUST_POLICY --policy-document file://iam/ecs-task-execution-trust.json
> ```
> before attaching to any AWS account!

Offline static check: `python scripts/validate_aws_project.py`.
