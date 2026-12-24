terraform {
  required_version = ">= 1.10.0"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 6.0"
    }
  }
}

# Variable contract for NexusFlow reusable VPC module (matches Phase 02 non-overlapping CIDR!)
variable "project_name" {
  type        = string
  description = "Short lowercase project prefix"
  validation {
    condition     = can(regex("^[a-z0-9-]+$", var.project_name))
    error_message = "project_name must be lowercase alphanumeric with hyphens."
  }
}

variable "vpc_cidr" {
  type        = string
  description = "RFC 1918 VPC CIDR block (e.g., 10.20.0.0/16)"
  validation {
    condition     = can(cidrhost(var.vpc_cidr, 0))
    error_message = "vpc_cidr must be a valid IPv4 CIDR block."
  }
}

variable "azs" {
  type        = list(string)
  description = "Two or more Availability Zones"
  validation {
    condition     = length(var.azs) >= 2
    error_message = "Provide at least 2 Availability Zones for high availability."
  }
}

variable "tags" {
  type    = map(string)
  default = {}
}
