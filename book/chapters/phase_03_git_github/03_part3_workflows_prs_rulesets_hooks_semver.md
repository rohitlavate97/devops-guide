# Phase 03 (Part 3) — Branching Strategies, PRs, Rulesets, Hooks, SemVer, and GitHub Actions Intro

## 3.7 GitFlow vs. Trunk-Based Development (Topics 11–12)

```mermaid
flowchart LR
    subgraph TBD["Trunk-Based Development (High-Performing SaaS / DORA Elite)"]
        TM1["main (always deployable!)"] --> TF1["feat/short-lived (<2 days)"]
        TF1 -- "PR + CI + Flag" --> TM2["main"]
        TM2 --> TAG["tag v1.4.0 -> Deploy"]
    end

    subgraph GF["GitFlow (Versioned SDKs / Long-Lived On-Prem Releases)"]
        GD["develop"] --> GFB["feature/*"]
        GFB --> GD
        GD --> GR["release/2.1"]
        GR --> GM["main (tagged v2.1.0)"]
        GM --> GH["hotfix/2.1.1"]
        GH --> GM
        GH -. "back-merge" .-> GD
    end
```

- **GitFlow:** Multiple permanent branches (`main`, `develop`, `release/*`, `hotfix/*`). Heavy merge overhead; **useful mainly** for packaged desktop/on-prem/mobile software maintaining multiple concurrent major versions (e.g., PostgreSQL 15/16/17 or RHEL 9/10).
- **Trunk-Based Development (TBD):** Single `main` trunk always kept green & releasable; tiny short-lived branches (`< 1–2 days`), **feature flags** decoupling *deployment* from *release*, automated CI gates. Strongly correlated with elite **DORA metrics** (high deployment frequency, low lead time for changes, low change failure rate, fast MTTR).

## 3.8 Pull Requests & Code Reviews (Topics 13–14)

- **Small PRs win:** Research consistently shows review defect detection plummets past **~400 lines changed**. Split refactors from behavior changes; use **Draft PRs** for early architecture feedback and **stacked PRs** for dependent changes.
- **High-signal review checklist:** (1) Correctness & edge cases, (2) Security (secrets, injection, authz, least privilege), (3) Failure handling (timeouts, retries, idempotency), (4) Observability (logs/metrics), (5) Tests covering failure paths, (6) Rollback/migration safety (expand-and-contract DB changes!).
- **`CODEOWNERS` (`.github/CODEOWNERS`):** Auto-assigns owning teams to paths—paired with a Ruleset requiring code-owner approval so nobody merges IAM, `nftables`, or production DB changes unreviewed!

## 3.9 GitHub Repository Rulesets & Administration (Topics 15 & 19)

> **Modern Shift — Repository Rulesets Supersede Classic Branch Protection:**  
> Always configure **Rulesets** (`Settings → Rules → Rulesets`) on modern GitHub repos/orgs:
> - **Layering:** Multiple overlapping rulesets stack (strictest wins—unlike classic single-rule branch protection).
> - **Evaluation Mode:** Dry-run rules against real team traffic before flipping to **Active**.
> - **Tag & Push Protection:** Protect `v*` tags from force-push/deletion, block oversized files, enforce path restrictions.
> - **Secret Scanning + Push Protection:** Blocks plaintext AWS keys, GitHub tokens, OpenAI keys, and private keys **before** the push even enters Git history!
> - **Additional Enterprise Controls:** Enforce org MFA/SSO, signed commits, Dependabot alerts & version updates (`.github/dependabot.yml`), disable `Allow GitHub Actions to approve PRs`, and restrict third-party Actions allow-lists.

## 3.10 Git Hooks (Topic 16)

Git invokes executable scripts at lifecycle events—**fail fast locally** before pushing broken code to CI:
- **Client-side** (`core.hooksPath .githooks` — bypassable with `--no-verify`, so **NEVER rely on hooks as a security boundary alone; always mirror checks in CI/Rulesets!**):
  - `pre-commit`: syntax checks (`bash -n`, `py_compile`), secret regex scan, block files > 1 MiB.
  - `commit-msg`: enforce Conventional Commits format.
  - `pre-push`: prevent accidental direct pushes to `main` or `master`.
- **Server-side** (GitHub Rulesets / enterprise pre-receive hooks on GHES): **unbypassable** enforcement.

## 3.11 Semantic Versioning 2.0.0 & Release Management (Topics 17–18)

**Format:** `MAJOR.MINOR.PATCH[-prerelease][+build]` (e.g., `2.4.1`, `3.0.0-rc.1`)
- **`MAJOR` (`X.0.0`):** Breaking public API/contract change (`feat!:` / `BREAKING CHANGE:`).
- **`MINOR` (`0.X.0`):** Backwards-compatible new capability (`feat:`).
- **`PATCH` (`0.0.X`):** Backwards-compatible bug/security fix (`fix:` / `perf:` optional).

**Release Checklist:** Keep `CHANGELOG.md` automated from Conventional Commits → run full CI + security scan → tag `vX.Y.Z` (signed, protected by Tag Ruleset) → publish GitHub Release with release notes & SHA-256 checksums / SBOM (Phase 15) → deploy via immutable artifact (never rebuild differently per env!).

## 3.12 Introduction to GitHub Actions (Topic 20 — Bridge to Phase 07)

**GitHub Actions** turns repository governance into automated enforcement: every PR triggers an isolated ephemeral runner executing checks required by your **Repository Ruleset** before the **Merge** button unlocks.

> **Critical 2026 Security Update — `actions/checkout@v7`:**  
> `actions/checkout@v7` (Node 24 runtime, replacing deprecated Node 20 runners) hardens against **"pwn request"** exploits by **refusing by default** to check out untrusted fork PR code inside `pull_request_target` or `workflow_run` workflows unless explicitly opted in (`allow-unsafe-pr-checkout: true`). Full triggers, matrices, reusable workflows, OIDC/AWS, Docker, K8s, and deep security hardening are covered in **Phase 07**.

```yaml
# Minimal PR quality gate preview (.github/workflows/pr-quality-gate.yml)
name: PR Quality Gate
on:
  pull_request:
    branches: [main]

permissions:
  contents: read   # Least-privilege GITHUB_TOKEN!

concurrency:
  group: pr-${{ github.ref }}
  cancel-in-progress: true

jobs:
  lint-and-test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - name: Run Python workflow tests
        run: python3 -m unittest discover -s projects/phase-03-github-team-workflow/tests -v
```
