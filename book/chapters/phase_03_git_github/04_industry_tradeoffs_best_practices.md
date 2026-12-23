# Phase 03 (Part 4) — Industry Application, Trade-Offs, and Production Best Practices

## 3.13 Industry-Level Application (Section D)

| Organization / Workload | Preferred Workflow | Key Governance Controls |
| :--- | :--- | :--- |
| **Startups** | GitHub Flow / lightweight TBD | Squash merge, 1 review, push protection, automated PR test check |
| **B2B SaaS** | Trunk-Based Dev + feature flags | Rulesets on `main`, `CODEOWNERS`, SemVer releases, automated Dependabot |
| **FinTech / Regulated** | TBD or gated `release/*` (SOC2/PCI) | **Signed commits/tags**, 2 approvals (no self-merge), audit logs, immutable artifacts, separation of duties (author != deployer) |
| **Open-Source Projects** | Fork + PR model | `actions/checkout@v7` fork protection, `DCO`/CLA checks, strict third-party Action allow-lists |
| **Enterprise Monorepos** | TBD + path-filtered CI + merge queue | `CODEOWNERS` per team, **GitHub Merge Queue** preventing broken `main`, `reftable` scale |
| **AI / ML Engineering** | Code in Git; **datasets/models in DVC/S3/HF Hub!** | Never commit `.pt`/`.safetensors`/`.parquet` (>100 MB breaks Git!), track hashes/pointers + prompt/eval configs in Git (Phase 16!) |

---

## 3.14 Comprehensive Trade-Off Analyses (Section E)

### E.1 Branching Models: Trunk-Based Development vs. GitHub Flow vs. GitFlow

| Criterion | **Trunk-Based Dev** | **GitHub Flow** | **GitFlow** |
| :--- | :--- | :--- | :--- |
| **Release velocity** | **Highest** (daily/hourly CD) | High (continuous) | Slow (batch releases) |
| **Merge conflict pain** | **Lowest** (tiny branches) | Low | High (`develop` ↔ `release` ↔ `hotfix`) |
| **Parallel major versions** | Harder (needs release branches only when forced) | Moderate | **Built-in** |
| **CI/feature-flag maturity needed** | **High** | Medium | Low |

### E.2 Merge Strategy: Squash vs. Merge Commit (`--no-ff`) vs. Rebase

- **Squash & Merge:** Cleanest `main` history, trivial 1-commit `git revert`, guarantees PR title matches Conventional Commit. *Trade-off:* loses granular per-commit bisect history inside a big PR (solve by keeping PRs small!).
- **Merge Commit (`--no-ff`):** Preserves full individual commits + branch context. *Trade-off:* cluttered `git log --graph` on busy teams.
- **Rebase & Merge:** Linear + granular commits. *Trade-off:* requires strong discipline; breaks if any commit in the PR wasn't green.

### E.3 Monorepo vs. Polyrepo

| Factor | **Monorepo** | **Polyrepo** |
| :--- | :--- | :--- |
| **Atomic cross-service changes** | **1 PR** updates API + client + Terraform | Coordinated multi-PR dance + version skew |
| **CI complexity** | High (needs path filtering, affected-graph cache) | Low per repo |
| **Access control** | Coarse (repo-level; `CODEOWNERS` mitigates) | Granular per repo |
| **Clone/Git performance** | Needs partial clone (`--filter=blob:none`) & `reftable` at scale | Always fast |

### E.4 Client-Side Hooks vs. Server-Side CI / Rulesets

- **Hooks (`.githooks`):** Sub-second feedback while coding; **easily bypassed** (`--no-verify`).
- **CI + Rulesets:** Slower (seconds–minutes); **unbypassable** security/quality enforcement. **Best practice:** run *both* (fast subset locally, full gate in GitHub!).

---

## 3.15 Production Best Practices Checklist (Section G)

- [ ] Default branch `main` protected by a **GitHub Repository Ruleset** (PR required, ≥1–2 approvals, dismiss stale approvals on push, required status checks, block force-push & deletion, linear history).
- [ ] Release tags (`v*`) protected by a separate **Tag Ruleset** (no overwrite, no delete).
- [ ] **Push Protection + Secret Scanning** enabled org-wide; if a secret *ever* leaks, **rotate/revoke the secret FIRST**—rewriting history (`git filter-repo`) never un-exposes a key already scraped by bots!
- [ ] **`.gitattributes`** enforces LF line endings for scripts, Dockerfiles, Makefiles, and YAML across Windows/macOS/Linux.
- [ ] **SSH/GPG commit signing** enabled for production/regulated teams; `pull.ff only`, `fetch.prune true`, `merge.conflictstyle zdiff3`, `rerere.enabled true`.
- [ ] Zero large binaries/datasets/model weights inside Git (use DVC/S3/object storage/OCI registries!).
- [ ] Never run `git push --force` on shared branches—use `--force-with-lease` strictly on personal feature branches.
- [ ] Always set least-privilege `permissions: contents: read` in GitHub Actions and keep `actions/checkout@v7`+ current (fork PR hardening!).
