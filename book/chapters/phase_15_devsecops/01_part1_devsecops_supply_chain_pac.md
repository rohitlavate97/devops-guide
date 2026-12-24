# Phase 15 — DevSecOps and Software Supply Chain Security

> **Verified Phase 15 Baseline (December 2026):**  
> **Trivy:** **`v0.77.0`** | **Sigstore Cosign:** **`v3.1.7`** | **Kyverno:** **`v1.20.0`** (**CEL-based policies replace legacy `ClusterPolicy`!**) | **HashiCorp Vault:** **`v2.2.3`** / **OpenBao:** **`v2.7.4`** (Linux Foundation open-source fork, PQC ML-DSA/ML-KEM!)  
> **Companion Project:** `projects/phase-15-devsecops/`

---

## 15.1 Secure SDLC & Automated Security Gates (Topics 1–12)

```mermaid
flowchart LR
    DEV["Pre-Commit / Push Protection / Gitleaks"] --> SAST["SAST: CodeQL v4 + SonarQube"]
    SAST --> SCA["SCA: Trivy fs + Dependency Review"]
    SCA --> IAC["IaC Scan: Checkov + Trivy config"]
    IAC --> IMG["Build + Trivy Image v0.77.0 + SBOM (SPDX/CycloneDX)"]
    IMG --> SIGN["Cosign v3.1.7 Keyless Sign + Attestation"]
    SIGN --> ADM["K8s Admission: Kyverno v1.20 CEL Policy (Enforce!)"]
    ADM --> DAST["Staging DAST: OWASP ZAP"]
```

| Security Layer | Tool | What It Catches |
| :--- | :--- | :--- |
| **Secret Detection** | Gitleaks + GitHub Push Protection | Hardcoded API keys, private keys, JWT secrets |
| **SAST** (static code) | **CodeQL `v4`**, SonarQube `2026.5 LTA` | SQLi, SSRF, XSS, deserialization flaws in source code |
| **SCA** (dependencies) | **Trivy `v0.77.0` `fs`**, Dependabot | CVEs in transitive JARs, `uv.lock`, `npm` |
| **IaC Scanning** | **Checkov**, `trivy config` | Public S3 buckets, `0.0.0.0/0` SSH, unencrypted RDS |
| **Container Scanning** | **Trivy `image`** | OS package & runtime CVEs before registry push |
| **DAST** (live runtime) | **OWASP ZAP** (baseline/API scan on staging!) | Missing headers, auth bypasses, live endpoint injection |

## 15.2 Secrets, SBOM, Signing, Supply Chain & Policy as Code (Topics 13–22)

- **Vault `v2.2.3` / OpenBao `v2.7.4` vs. AWS Secrets Manager:** Vault/OpenBao excel at **dynamic short-lived DB/SSH/PKI secrets** & multi-cloud identity with post-quantum readiness; **AWS Secrets Manager** gives zero-ops AWS-native rotation (used with **External Secrets Operator** syncing into K8s `Secret`s!).
- **SBOM (Software Bill of Materials):** Emit **SPDX** or **CycloneDX** JSON per release (via `trivy image --format cyclonedx` or BuildKit `sbom: true`) so zero-day alerts (`Log4Shell`-style) answer *"which services ship this library?"* in seconds!
- **Image Signing & SLSA:** Sign immutable `@sha256:...` digests via **Cosign `v3.1.7`** keyless OIDC (Sigstore bundles, P-384 support) + **`actions/attest-build-provenance@v4`**.
- **Kyverno `v1.20.0` CEL Policy as Code (Major 2026 Shift!):** Kyverno `v1.20.0` replaces legacy `ClusterPolicy` / `CleanupPolicy` formats with **CEL-based policy resources** (`ValidatingPolicy` under `policies.kyverno.io/v1` — faster, aligned with Kubernetes native `ValidatingAdmissionPolicy`!). Enforce non-root, disallow `:latest`, and verify image signatures **at cluster admission**!
