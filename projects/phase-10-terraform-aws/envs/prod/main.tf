# Production root module — S3 native locking (use_lockfile = true, NO DynamoDB needed!)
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
  tags = {
    CostCenter = "platform-core"
  }
}

resource "aws_kms_key" "artifacts" {
  description             = "KMS key for NexusFlow S3 artifacts and backups"
  enable_key_rotation     = true
  deletion_window_in_days = 30
  lifecycle {
    prevent_destroy = true
  }
}

module "backups_bucket" {
  source      = "../../modules/secure_s3"
  bucket_name = "nexusflow-backups-prod-replace-me"
  kms_key_arn = aws_kms_key.artifacts.arn
}

output "vpc_id" {
  value = module.network.vpc_id
}

output "private_app_subnet_ids" {
  value = module.network.private_app_subnet_ids
}
