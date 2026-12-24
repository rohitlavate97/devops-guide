# Phase 11 (Part 4) — Exercises and Interview Preparation

## 11.6 Practical Exercises (Section H)
- **Beginner:** (1) Draw Shared Responsibility boundaries for EC2 vs Fargate vs RDS vs S3; (2) explain SG vs NACL on ephemeral return ports; (3) calculate NAT GW savings moving 5 TB/mo S3 backups onto an S3 Gateway Endpoint; (4) verify `aws accessanalyzer validate-policy` syntax.
- **Intermediate:** (5) Fix a vulnerable `ForAllValues` policy missing a `Null` check; (6) tighten an `iam:PassRole` `*` statement to exact role ARN + `iam:PassedToService`; (7) configure ALB + health check routing `/api/v1/orders` to ECS Fargate in private subnets; (8) set AWS Budgets alert at 80% forecast.
- **Advanced:** (9) Design Multi-AZ failover drill cutting over RDS Multi-AZ primary and measuring recovery time; (10) enable IMDSv2 enforcement across an ASG Launch Template; (11) migrate an x86 Java container to Graviton (`arm64`) multi-arch via Phase 07 Buildx; (12) complete an AWS Well-Architected Reliability & Cost check on `ha_stack.tf`.

## 11.7 Interview Preparation (Section I)
1. **Security Groups vs. NACLs?** SGs = stateful ENI allow-only firewall; NACLs = stateless subnet firewall supporting explicit `Deny` (must allow ephemeral return ports!).
2. **ALB vs. NLB?** ALB operates at L7 (HTTP/2, host/path routing, WAF, OIDC); NLB operates at L4 (ultra-low latency, static Elastic IPs, TCP/UDP passthrough).
3. **Why use an S3 VPC Gateway Endpoint?** Keeps S3 traffic off the public Internet AND eliminates NAT Gateway per-GB processing charges (**FREE endpoint!**).
4. **Why is `ForAllValues` dangerous without a `Null` check?** Evaluates to `true` when the request key is absent/empty (vacuous truth), unintentionally allowing unscoped requests!
5. **Why does `iam:PassRole` on `Resource: "*"` create privilege escalation?** Lets a principal launch EC2/Lambda/ECS attached to *any* role in the account—including Administrator!
6. **ECS Fargate vs. EKS?** Fargate wins on minimal ops for standard microservices; EKS wins for Kubernetes ecosystem portability, Helm/Argo CD, service mesh, and GPU AI operators (Phase 12!).
7. **IMDSv1 vs. IMDSv2?** IMDSv2 mandates session-oriented `PUT` token headers (`HttpTokens: required`), neutralizing SSRF metadata credential theft.
8. **What is the confused-deputy problem in IAM trust policies?** A service could be tricked by another AWS account into assuming your role; defend using `aws:SourceAccount` and `aws:SourceArn` conditions!
