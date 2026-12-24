# Run with: terraform test (zero AWS bill — uses mock_provider!)
mock_provider "aws" {}

variables {
  project_name = "nexusflow-test"
  vpc_cidr     = "10.20.0.0/16"
  azs          = ["us-east-1a", "us-east-1b"]
}

run "verify_vpc_and_subnet_tiers" {
  command = plan

  assert {
    condition     = length(aws_subnet.public) == 2
    error_message = "Expected 2 public subnets across 2 AZs"
  }

  assert {
    condition     = aws_subnet.public["us-east-1a"].cidr_block == "10.20.0.0/24"
    error_message = "AZ-a public subnet must be 10.20.0.0/24"
  }

  assert {
    condition     = aws_subnet.private_app["us-east-1a"].cidr_block == "10.20.16.0/20"
    error_message = "AZ-a private app subnet must be 10.20.16.0/20"
  }

  assert {
    condition     = aws_subnet.private_data["us-east-1b"].cidr_block == "10.20.65.0/24"
    error_message = "AZ-b private data subnet must be 10.20.65.0/24"
  }
}
