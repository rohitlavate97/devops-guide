# NexusFlow Enterprise AI Platform — Phase 20 Capstone

Unified blueprint, automated cross-phase invariant verifier, SLO error-budget calculator, illustrative FinOps reference model, and SEV-1 incident runbook integrating all **20 phases** (`phase-01-*` through `phase-20-*`).

```bash
python -m unittest discover -s tests -v
python src/capstone_verifier.py
```

> **Verification Scope:** Runs offline with Python 3.12+ standard library only. Checks repository completeness, declarative layer invariants, SLO/DR/FinOps calculations, and negative regression cases. Live cloud/cluster execution (AWS Access Analyzer, Terraform apply, EKS/Argo CD/Kyverno, `vLLM` GPU clusters) must be performed in a target staging environment.
