# NexusFlow GitHub Actions CI/CD Suite — Phase 07 (8 Practical Workflows)

Contains all **8 production-style workflows** (Java CI + CodeQL, Full-Stack parallel CI, Docker Buildx + SBOM + Attestation, AWS OIDC Deploy, Kubernetes Helm Deploy, Terraform CI/CD, AI/ML CI, Enterprise Multi-Env Promotion), a reusable **Composite Action**, a **security linter**, and unit tests.

```bash
python scripts/validate_workflows.py
python -m unittest discover -s tests -v
```
*(In production, replace `@vX` tags with full 40-char commit SHAs `# vX.Y.Z` managed by Dependabot!)*
