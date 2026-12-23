# Phase 07 (Part 8) — Subsection I: GitHub Actions vs. Jenkins

## 7.10 Eleven-Dimension Enterprise Comparison

| Dimension | **GitHub Actions** | **Jenkins (Phase 08)** |
| :--- | :--- | :--- |
| **Architecture** | Managed SaaS event-driven control plane + ephemeral runners | Self-hosted Java controller + distributed agents |
| **Runner / Agent Mgmt** | Zero ops (hosted); K8s ARC for self-hosted | You patch/upgrade controller, Java, plugins, agents, HA |
| **Scalability** | Elastic burst horizontally in seconds | Scales well with K8s/EC2 agent plugins; controller can bottleneck |
| **Security Model** | Native OIDC, Environments, Rulesets, Push Protection, `GITHUB_TOKEN` | Requires careful RBAC, Vault/Creds plugin, agent isolation, plugin CVE patching |
| **Reusability** | Marketplace Actions + `workflow_call` + Composite Actions | 1,800+ plugins + Groovy Shared Libraries (powerful, fragile upgrades!) |
| **Maintenance Burden** | **Very low** | **High** (plugin dependency hell!) |
| **Cost Model** | Free tier + per-minute billing (private repos; watch heavy monorepos!) | Compute-only infra cost + **engineer ops labor** (often dominates!) |
| **Enterprise Adoption** | Default for new cloud-native/GitHub teams | Deeply entrenched in banks, legacy on-prem, air-gapped fleets |
| **Cloud Integration** | First-class OIDC to AWS/Azure/GCP | Good via plugins / IAM instance roles |
| **Kubernetes Integration** | Excellent (`helm`, Argo CD, ARC runners) | Strong (Jenkins Kubernetes plugin ephemeral pod agents) |
| **Best Use Cases** | GitHub-hosted code, OSS, SaaS, fast OIDC/Docker/K8s CI/CD | Complex custom Groovy pipelines, non-GitHub VCS, air-gapped on-prem, legacy enterprise migrations |

## When to Choose Which — Or Both Together!

- **Choose GitHub Actions** when your source lives on GitHub and you want minimal platform maintenance, native PR/Ruleset/CodeQL/OIDC integration, and modern reusable YAML.
- **Choose Jenkins** when compliance mandates fully air-gapped self-hosted orchestration, non-GitHub VCS (Bitbucket Server/Perforce), or massive existing Groovy Shared Library investments.
- **Hybrid ("Both Together"):** Common in enterprises migrating gradually—keep **GitHub Actions** for fast PR CI, linting, CodeQL, Docker builds, and security gates, while triggering legacy **Jenkins** jobs via webhook/API strictly for mainframe/on-prem release steps until retired!
