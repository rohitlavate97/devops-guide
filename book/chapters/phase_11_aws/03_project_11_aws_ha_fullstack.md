# Phase 11 (Part 3) — Industry Project 11: Highly Available AWS Full-Stack

```text
projects/phase-11-aws-ha-fullstack/
├── README.md
├── iam/
│   ├── app-secrets-policy.json          # Least-privilege KMS/Secrets read policy
│   └── ecs-task-execution-trust.json    # Confused-deputy guarded (aws:SourceAccount)
├── terraform/ha_stack.tf                # S3 Gateway EP, SG chain, TLS 1.3 ALB, RDS PG18 Multi-AZ
├── scripts/validate_aws_project.py      # Offline static checker
└── tests/test_aws_project.py            # Automated unit test suite (incl. negative checks)
```

## Key Security & HA Configuration Excerpts (`terraform/ha_stack.tf`)

```hcl
resource "aws_vpc_endpoint" "s3" {
  vpc_id            = var.vpc_id
  service_name      = "com.amazonaws.us-east-1.s3"
  vpc_endpoint_type = "Gateway"
  route_table_ids   = var.private_route_table_ids
}

resource "aws_lb" "edge" {
  name                       = "nexusflow-alb"
  load_balancer_type         = "application"
  security_groups            = [aws_security_group.alb.id]
  subnets                    = var.public_subnet_ids
  drop_invalid_header_fields = true
}

resource "aws_lb_listener" "https" {
  load_balancer_arn = aws_lb.edge.arn
  port              = 443
  protocol          = "HTTPS"
  ssl_policy        = "ELBSecurityPolicy-TLS13-1-2-2021-06"
  certificate_arn   = var.acm_cert_arn
  default_action {
    type             = "forward"
    target_group_arn = aws_lb_target_group.orders.arn
  }
}

resource "aws_db_instance" "postgres" {
  identifier                  = "nexusflow-prod-pg"
  engine                      = "postgres"
  engine_version              = "18"
  instance_class              = "db.t4g.medium"
  storage_type                = "gp3"
  storage_encrypted           = true
  kms_key_id                  = var.kms_key_arn
  multi_az                    = true
  publicly_accessible         = false
  manage_master_user_password = true
  backup_retention_period     = 14
  deletion_protection         = true
  lifecycle { prevent_destroy = true }
}
```

## Validation & Honest Scope Notice

```bash
python projects/phase-11-aws-ha-fullstack/scripts/validate_aws_project.py
python -m unittest discover -s projects/phase-11-aws-ha-fullstack/tests -v

# Mandatory cloud/AWS CLI step before production apply (NOT run offline here):
aws accessanalyzer validate-policy --policy-type IDENTITY_POLICY \
  --policy-document file://projects/phase-11-aws-ha-fullstack/iam/app-secrets-policy.json
aws accessanalyzer validate-policy --policy-type RESOURCE_POLICY \
  --policy-document file://projects/phase-11-aws-ha-fullstack/iam/ecs-task-execution-trust.json
```

> [!WARNING]
> Offline static checks verify JSON structure, `aws:SourceAccount`, wildcard rejection, and Terraform HA attributes, **but do NOT replace AWS IAM Access Analyzer `validate-policy` or `terraform plan` against a live AWS sandbox account.**
