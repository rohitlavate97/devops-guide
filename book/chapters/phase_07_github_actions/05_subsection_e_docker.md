# Phase 07 (Part 5) — Subsection E: GitHub Actions and Docker

## 7.6 Container Supply-Chain Pipeline (Buildx → Scan → SBOM → Sign → Attest)

```mermaid
flowchart LR
    SRC["Source + Dockerfile (multi-stage)"] --> BX["Buildx + BuildKit (type=gha cache, amd64/arm64)"]
    BX --> TRV["Trivy Image Scan (CRITICAL/HIGH gate)"]
    TRV --> SBOM["Syft / BuildKit SBOM (SPDX / CycloneDX)"]
    SBOM --> PUSH["Push by Immutable Digest (GHCR / ECR / Docker Hub)"]
    PUSH --> SIGN["Cosign Keyless Sign (OIDC) + actions/attest-build-provenance@v4"]
```

- **BuildKit + GHA Cache:** `cache-from: type=gha` and `cache-to: type=gha,mode=max` cuts rebuilds from 5 minutes to ~30 seconds!
- **Tagging Strategy:** **Never deploy `:latest`!** Tag immutably with `sha-<short>` and SemVer `vX.Y.Z` (`docker/metadata-action`) and reference **by `@sha256:...` digest** in Kubernetes/Argo CD (Phases 12–13)!
- **Multi-platform:** `platforms: linux/amd64,linux/arm64` supports AWS Graviton (`arm64` = ~20% cheaper compute!).
- **Registry Auth:**
  - **GHCR (`ghcr.io`):** uses `GITHUB_TOKEN` with `packages: write` (zero extra secrets!).
  - **AWS ECR:** uses **OIDC** + `aws-actions/amazon-ecr-login` (zero static IAM keys!).
  - **Docker Hub:** scoped PAT in secret (avoid account-wide password).
- **Signing & SBOM:** Generate SPDX/CycloneDX SBOM (`provenance: true, sbom: true` in `docker/build-push-action`), sign keyless via **Sigstore Cosign** (Fulcio/Rekor using GitHub OIDC!), and attach SLSA provenance via **`actions/attest-build-provenance@v4`** (wrapping `actions/attest`!).
