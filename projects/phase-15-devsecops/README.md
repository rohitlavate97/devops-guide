# NexusFlow Enterprise DevSecOps Pipeline — Phase 15 Project

Integrates Gitleaks, **Trivy `v0.77.0`** (FS/IaC/Image + CycloneDX SBOM), Checkov, **Cosign `v3.1.7`** keyless OIDC signing, **Kyverno `v1.20.0` CEL `ValidatingPolicy`**, and **External Secrets Operator** (AWS Secrets Manager / **Vault `v2.2.3`** / **OpenBao `v2.7.4`**).

```bash
python scripts/validate_devsecops.py
```
