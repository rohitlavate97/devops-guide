# Phase 10 (Part 3) — Industry Project 10: Reusable AWS Terraform Suite

```text
projects/phase-10-terraform-aws/
├── envs/prod/main.tf                 # Thin production root (S3 use_lockfile=true, AWS v6)
├── modules/
│   ├── secure_s3/main.tf             # KMS-encrypted, versioned, public-access-blocked S3
│   └── vpc/
│       ├── main.tf                   # 2-AZ public/private app/data VPC + NAT + routes
│       ├── variables.tf              # Typed inputs + CIDR validation
│       └── tests/vpc.tftest.hcl      # Native mock-provider unit tests
├── scripts/validate_tf_repo.py       # Offline static policy checker
└── tests/test_tf_project.py          # Automated Python test suite
```

## Complete Production Root Module (`projects/phase-10-terraform-aws/envs/prod/main.tf`)

```hcl
terraform {
  required_version = ">= 1.10.0"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 6.0"
    }
  }
  backend "s3" {
    bucket       = "nexusflow-tfstate-prod-replace-me"
    key          = "prod/foundation.tfstate"
    region       = "us-east-1"
    encrypt      = true
    use_lockfile = true
  }
}

provider "aws" {
  region = "us-east-1"
  default_tags {
    tags = {
      Environment = "prod"
      Platform    = "nexusflow"
      ManagedBy   = "terraform"
    }
  }
}

module "network" {
  source       = "../../modules/vpc"
  project_name = "nexusflow-prod"
  vpc_cidr     = "10.20.0.0/16"
  azs          = ["us-east-1a", "us-east-1b"]
  tags         = { CostCenter = "platform-core" }
}

resource "aws_kms_key" "artifacts" {
  description             = "KMS key for NexusFlow S3 artifacts and backups"
  enable_key_rotation     = true
  deletion_window_in_days = 30
  lifecycle { prevent_destroy = true }
}

module "backups_bucket" {
  source      = "../../modules/secure_s3"
  bucket_name = "nexusflow-backups-prod-replace-me"
  kms_key_arn = aws_kms_key.artifacts.arn
}
```

## Validation & Live Execution Commands

```bash
# Offline static & unit verification (zero AWS creds needed)
python projects/phase-10-terraform-aws/scripts/validate_tf_repo.py
python -m unittest discover -s projects/phase-10-terraform-aws/tests -v

# With Terraform >= 1.10 CLI installed locally
terraform -chdir=projects/phase-10-terraform-aws/modules/vpc init -backend=false
terraform -chdir=projects/phase-10-terraform-aws/modules/vpc test
terraform -chdir=projects/phase-10-terraform-aws/envs/prod init -backend=false
terraform -chdir=projects/phase-10-terraform-aws/envs/prod validate
```

- **Failure Simulation:** Remove `use_lockfile = true` or `prevent_destroy = true` in a temp copy and confirm `validate_tf_repo.py` fails immediately.
