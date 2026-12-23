# Phase 07 (Part 6) — Subsections F & G: GitHub Actions with AWS and Kubernetes

## 7.7 Subsection F — AWS OIDC Federation (Zero Long-Lived Keys!)

**Never store `AWS_ACCESS_KEY_ID` + `AWS_SECRET_ACCESS_KEY` in GitHub Secrets!** Static keys leak, never expire, and have broad blast radius. Instead, configure **OpenID Connect (OIDC)** between GitHub and AWS IAM:

```mermaid
sequenceDiagram
    participant GHA as "GitHub Actions Runner"
    participant OIDC as "GitHub OIDC Provider"
    participant STS as "AWS STS (AssumeRoleWithWebIdentity)"
    participant AWS as "AWS (ECR / S3 / ECS / EKS / Terraform)"

    GHA->>OIDC: Request signed JWT (permissions: id-token: write)
    OIDC-->>GHA: Short-lived JWT (sub=repo:org/repo:environment:prod)
    GHA->>STS: Exchange JWT for temporary STS creds (15-60m TTL)
    STS->>STS: Verify IAM Trust Policy matches exact repo + branch/env!
    STS-->>GHA: Temp AccessKeyId + SecretAccessKey + SessionToken
    GHA->>AWS: Deploy ECR / S3 / ECS / EKS / Terraform
```

**Critical IAM Trust Policy Condition:** Always restrict `token.actions.githubusercontent.com:sub` to the exact repo **and** branch/environment (e.g., `repo:rohitlavate97/devops-guide:environment:prod`), **never** `repo:org/*`!

**AWS Target Integration Patterns:**
- **S3 / CloudFront (React/Angular):** `aws s3 sync dist/ s3://... --delete` + CloudFront invalidation.
- **EC2:** SSM Send-Command (`aws ssm send-command`) — zero inbound SSH port 22!
- **ECR + ECS:** Build/push image → render task definition with immutable digest → `aws ecs update-service --force-new-deployment` + `wait services-stable`.
- **EKS:** `aws eks update-kubeconfig --name <cluster>` → `helm upgrade --install --atomic` (details in Phase 12).
- **Terraform:** `plan` on PR (comment diff, read-only role!), `apply` on `main` (write role scoped via GitHub Environment approval!).

## 7.8 Subsection G — GitHub Actions & Kubernetes / GitOps

- **Auth:** Short-lived OIDC tokens (`aws eks update-kubeconfig` or kubeconfig **never** committed!).
- **Validate BEFORE deploy:** `helm lint`, `helm template | kubeconform -strict`, `kubectl apply --dry-run=server`.
- **Rollout safety:** `helm upgrade --install --atomic --timeout 5m` or `kubectl rollout status deployment/order-service --timeout=180s` (auto-rollback on failed readiness probes!).
- **Modern Best Practice (Push vs. Pull GitOps — Phase 13):** Instead of giving CI direct cluster-admin write access to prod EKS, have GitHub Actions **commit the new image digest into a GitOps manifest repo** and let **Argo CD** reconcile inside the cluster!
