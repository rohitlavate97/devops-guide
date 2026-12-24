# Phase 15 — DevSecOps and Software Supply Chain Security

> **Verified Phase 15 Baseline (December 2026):**  
> **Scanners:** **Trivy `v0.77.0`** (FS + container + IaC + SBOM) | **Checkov** | **CodeQL** | **OWASP ZAP** | **SonarQube `2026.5 LTA` / `2026.6`**  
> **Signing & Secrets:** **Cosign `v3.1.7`** (Sigstore keyless OIDC) | **HashiCorp Vault `v2.2.3`** / **OpenBao `v2.7.4`** (LF OSS fork with PQC ML-DSA/ML-KEM) | **External Secrets Operator `v1`**  
> **Policy as Code:** **Kyverno `v1.20.0`** (CEL-based **`ValidatingPolicy`** — replacing legacy `ClusterPolicy`!)  
> **Companion Project:** `projects/phase-15-devsecops/`

---

## 15.1 Secure SDLC & Shift-Left Security Architecture

Bolt-on security reviews at the end of a sprint slow releases and still miss supply-chain compromises. **DevSecOps** automates layered **preventive, detective, and admission controls** directly into developer workstations, CI pipelines, artifact registries, and Kubernetes API admission.

```mermaid
flowchart TB
    DEV["Developer Workstation (Pre-Commit + Push Protection)"] --> PR["Pull Request (SAST / CodeQL + SCA + Secret Scan + Checkov)"]
    PR --> BUILD["BuildKit Multi-Stage + CycloneDX/SPDX SBOM + Trivy Image"]
    BUILD --> SIGN["Cosign v3.1.7 Keyless OIDC Sign + SLSA Attestation"]
    SIGN --> REG["Amazon ECR / GHCR (Immutable @sha256 Digest)"]
    REG --> ADM["Kyverno v1.20.0 CEL ValidatingPolicy (Verify Signature + PSS)"]
    VLT["Vault v2.2.3 / OpenBao v2.7.4 / AWS Secrets Mgr"] --> ESO["External Secrets Operator (1h Rotation)"]
    ESO --> POD["Hardened Pod (UID 10001, readOnlyRootFS, Zero Static Keys)"]
    ADM --> POD
    POD --> DAST["OWASP ZAP Dynamic Scan (Staging)"]
```

### Complete Security Testing Taxonomy

| Control | What It Catches | When It Runs | NexusFlow Tooling |
| :--- | :--- | :--- | :--- |
| **Secret Scanning** | Hardcoded API keys, AWS tokens, private PEMs | Pre-commit, Push Protection, CI | GitHub Push Protection + Gitleaks |
| **SAST** | SQLi, command injection, SSRF, unsafe deserialization in *your* code | Every PR | CodeQL (`codeql-action@v4`), SonarQube |
| **SCA** | Known CVEs & license issues in *transitive* deps | Every PR + nightly | **Trivy `v0.77.0` `fs`**, Dependabot |
| **IaC Scanning** | Public S3, unencrypted RDS, `0.0.0.0/0` SSH, root containers | Every PR | **Trivy `config`**, **Checkov** |
| **Container Scanning** | Base-image OpenSSL/glibc/musl CVEs | Build + scheduled registry re-scan | **Trivy `image`** (`--ignore-unfixed`) |
| **DAST** | Live auth bypass, XSS, CSRF, broken headers on running staging app | Post-deploy staging | **OWASP ZAP** baseline/API scan |
| **Policy as Code** | `:latest` tags, privileged pods, unsigned images | Cluster admission | **Kyverno `v1.20.0` CEL `ValidatingPolicy`** |

## 15.2 Software Supply-Chain Security: SBOM, Cosign & Kyverno CEL

1. **SBOM (Software Bill of Materials):** Generate **CycloneDX** (`sbom.cdx.json`) or **SPDX** JSON on every build so when the next Log4Shell-scale zero-day hits, security answers *"which running services include library X?"* in seconds via inventory search instead of emergency container spelunking!
2. **Keyless Signing (`Cosign v3.1.7`):** Eliminates long-lived GPG/signing private keys! GitHub Actions exchanges its OIDC JWT for a short-lived **Fulcio** certificate logged immutably to **Rekor**, binding the image digest (`@sha256:...`) to the exact repo, commit SHA, and workflow file.
3. **Kyverno `v1.20.0` Shift (`ValidatingPolicy`):** Legacy Kyverno `ClusterPolicy` APIs are superseded by Kubernetes-native **CEL (Common Expression Language)** **`ValidatingPolicy`** (`policies.kyverno.io/v1`) — evaluated in-process with dramatically faster admission latency and cleaner audit ergonomics!

## 15.3 Secrets Management: Vault `v2.2.3`, OpenBao `v2.7.4` & ESO

- **Vault vs. OpenBao vs. AWS Secrets Manager:**

| Engine | License / Model | Best Fit |
| :--- | :--- | :--- |
| **AWS Secrets Manager** | Managed SaaS (per secret + API call) | AWS-first orgs wanting automatic RDS rotation with zero ops |
| **HashiCorp Vault `v2.2.3`** | Enterprise / BSL | Dynamic short-lived DB/SSH/PKI leases across multi-cloud |
| **OpenBao `v2.7.4`** | **Linux Foundation OSS fork** (MPL-2.0, PQC ML-DSA/ML-KEM) | Teams avoiding BSL licensing while keeping full Vault-compatible APIs |

- **External Secrets Operator (ESO):** Syncs encrypted secrets from Vault/OpenBao/AWS Secrets Manager into Kubernetes `Secret` objects on a `refreshInterval` (e.g., `1h`), keeping Git completely free of credentials! Always enable **KMS envelope encryption on `etcd`** and **Audit Mode first** before switching new Kyverno policies to `Deny`!

## 15.4 DevSecOps Troubleshooting & Incident Playbook

| Symptom | Root Cause | Diagnostic / Recovery |
| :--- | :--- | :--- |
| **Deploy blocked by Kyverno `Deny`** | `:latest` tag, root UID, or unsigned digest | Inspect `kubectl get events -n <ns>` for exact CEL message; fix manifest/sign |
| **False-positive CI block on unfixed CVE** | Upstream distro has no patch yet | Use `--ignore-unfixed` temporarily + tracked expiry exception file (never permanent ignore!) |
| **`ExternalSecret` stuck `SecretSyncedError`** | Pod Identity / Vault role missing path permission | `kubectl describe externalsecret <name>` — verify IAM/Vault policy path |
| **Secret accidentally committed to Git** | Bypassed local hook | **ROTATE/REVOKE SECRET IMMEDIATELY** (history rewrite alone is NOT enough — assume leaked!) |
| **ZAP scan fails on auth routes** | Missing OpenAPI spec or bearer test token | Pass read-only staging synthetic user JWT; never run destructive ZAP rules against prod |
