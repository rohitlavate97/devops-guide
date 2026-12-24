# Phase 15 (Part 2) — Project 15, Exercises & Interview Prep

## 15.5 Industry Project 15: End-to-End DevSecOps Gate (`projects/phase-15-devsecops/`)

```text
projects/phase-15-devsecops/
├── external-secrets/order-service-secret.yaml       # ESO v1 ExternalSecret sync
├── policies/require-nonroot-and-no-latest.yaml      # Kyverno v1.20.0 CEL ValidatingPolicy
├── workflows/devsecops-gate.yml                     # Gitleaks + Trivy 0.77 + SBOM + Checkov + Cosign 3.1
├── scripts/validate_devsecops.py                    # Offline static checker
└── tests/test_devsecops.py                          # Automated unit tests
```

### Kyverno `v1.20.0` CEL Policy (`policies/require-nonroot-and-no-latest.yaml`)

```yaml
apiVersion: policies.kyverno.io/v1
kind: ValidatingPolicy
metadata:
  name: require-nonroot-and-no-latest
spec:
  validationActions: [Deny]
  matchConstraints:
    resourceRules:
      - apiGroups: [""]
        apiVersions: ["v1"]
        operations: ["CREATE", "UPDATE"]
        resources: ["pods"]
  validations:
    - expression: "object.spec.containers.all(c, !c.image.endsWith(':latest'))"
      message: "Mutable ':latest' image tags are forbidden — pin an immutable version or @sha256 digest."
    - expression: "has(object.spec.securityContext) && object.spec.securityContext.runAsNonRoot == true"
      message: "Pods must enforce spec.securityContext.runAsNonRoot: true."
```

### External Secrets Operator (`external-secrets/order-service-secret.yaml`)

```yaml
apiVersion: external-secrets.io/v1
kind: ExternalSecret
metadata:
  name: order-service-db-creds
  namespace: nexus-prod
spec:
  refreshInterval: 1h
  secretStoreRef: { name: aws-secretsmanager-store, kind: ClusterSecretStore }
  target: { name: order-service-db, creationPolicy: Owner }
  data:
    - secretKey: DATABASE_URL
      remoteRef: { key: nexusflow/prod/order-service, property: database_url }
```

### Run Offline Validation

```bash
python projects/phase-15-devsecops/scripts/validate_devsecops.py
python -m unittest discover -s projects/phase-15-devsecops/tests -v
```

> [!NOTE]
> `workflows/devsecops-gate.yml` echoes the exact `gitleaks`, `trivy`, `checkov`, and `cosign` CLI invocations safely for offline teaching repos — remove `echo` wrappers in your live CI repo with real images/digests and OIDC permissions.

## 15.6 Exercises (Section H)
- **Beginner:** (1) Run `trivy fs .` and inspect HIGH/CRITICAL findings; (2) generate a CycloneDX SBOM (`sbom.cdx.json`) for Project 09; (3) explain why rewriting Git history never fixes a leaked key.
- **Intermediate:** (4) Test `require-nonroot-and-no-latest.yaml` in `Audit` mode against a `:latest` root pod; (5) wire ESO to LocalStack/OpenBao dev mode; (6) run Checkov against Phase 10/11 Terraform files.
- **Advanced:** (7) Configure keyless **Cosign `v3.1.7`** image verification inside Kyverno `ValidatingPolicy` (reject unsigned images!); (8) design a **secret-rotation runbook** covering DB password + KMS + JWT signing key zero-downtime rollover.

## 15.7 Interview Preparation (Section I)
1. **SAST vs. SCA vs. DAST?** SAST analyzes *your* source code statically; SCA scans *third-party/transitive* packages for known CVEs & licenses; DAST probes the *live running* staging application dynamically over HTTP.
2. **Why Cosign keyless signing over static GPG keys?** Eliminates key-storage/rotation liability by binding short-lived Fulcio certs + GitHub OIDC identity into an auditable Rekor transparency log.
3. **Why is `:latest` banned in production?** Mutable tags break reproducibility, hide which code runs across pods, and defeat rollback/SBOM audit trails. Always pin `@sha256:...` digests!
4. **Why OpenBao `v2.7.4` vs. HashiCorp Vault `v2.2.3`?** OpenBao provides an MPL-2.0 Linux Foundation open-source drop-in compatible with Vault APIs (adding PQC ML-DSA/ML-KEM) for teams avoiding BSL licensing.
5. **What is the safest rollout sequence for a new Kyverno `Deny` policy?** Deploy in **`Audit`** mode first → inspect policy reports across all namespaces for 1–2 weeks → fix offending workloads → switch to **`Deny`** on new namespaces/deploys without causing an unplanned outage!
