# NexusFlow Reusable AWS Terraform Modules — Phase 10 Project

Targets **Terraform `>= 1.10.0`** (or OpenTofu) and **AWS Provider `~> 6.0`**, using **S3 native state locking (`use_lockfile = true`, no DynamoDB table!)**, reusable `vpc` + `secure_s3` modules (matching Phase 02 non-overlapping `10.20.0.0/16` CIDR), KMS key rotation, `prevent_destroy`, and mocked **`terraform test`** (`.tftest.hcl`).

```bash
python scripts/validate_tf_repo.py
python -m unittest discover -s tests -v
# With Terraform >= 1.10 installed:
terraform -chdir=modules/vpc init -backend=false && terraform -chdir=modules/vpc test
```
