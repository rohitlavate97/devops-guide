# Phase 15 (Part 2) — Industry Project 15, Exercises & Interview Prep

## 15.3 Enterprise DevSecOps Pipeline (`projects/phase-15-devsecops/`)
- `workflows/devsecops-gate.yml`: Gitleaks + Trivy `v0.77.0` (`fs`, `config`, `image`, CycloneDX SBOM) + Checkov + Cosign `v3.1.7` keyless OIDC signing + staging OWASP ZAP baseline scan (`actions/checkout@v7`, least-privilege `permissions:`).
- `policies/require-nonroot-and-no-latest.yaml`: **Kyverno `v1.20.0` CEL `ValidatingPolicy`** blocking root pods and mutable `:latest` tags!
- `external-secrets/order-service-secret.yaml`: **External Secrets Operator (`ExternalSecret`)** pulling from AWS Secrets Manager / Vault / OpenBao (zero secrets in Git!).
- `scripts/validate_devsecops.py`: offline policy & workflow linter.

## 15.4 Exercises & Interview Prep (Sections H & I)
- **Exercises:** (1) Run `trivy fs .` and generate a CycloneDX SBOM; (2) scan `projects/phase-10-terraform-aws` with Checkov; (3) test Kyverno CEL `ValidatingPolicy` rejecting a `:latest` root pod in `kind`; (4) verify a Cosign `v3.1.7` bundle signature; (5) configure OWASP ZAP baseline against staging `order-service`; (6) integrate External Secrets Operator syncing a secret from OpenBao `v2.7.4`.
- **Interview Q&A:**
  1. **SAST vs DAST vs SCA?** SAST scans *your* source code statically; SCA checks *third-party libraries* for CVEs; DAST probes the *running app* over HTTP.
  2. **Why generate an SBOM per release?** Turns a 48-hour incident scramble during a zero-day CVE into a 10-second inventory query across every deployed artifact.
  3. **What changed in Kyverno `v1.20.0`?** CEL-based policy types (`ValidatingPolicy`) fully replaced legacy `ClusterPolicy` / `CleanupPolicy`, matching native Kubernetes CEL admission.
  4. **HashiCorp Vault vs OpenBao vs AWS Secrets Manager?** Vault (`v2.2.3`) & OpenBao (`v2.7.4`, LF open-source fork) excel at dynamic short-lived credentials across clouds/on-prem; Secrets Manager excels at zero-ops AWS-native rotation.
  5. **Why verify signatures at Kubernetes admission?** Stops compromised registries or manual `kubectl apply` pushes from running unsigned/untrusted images in production!
