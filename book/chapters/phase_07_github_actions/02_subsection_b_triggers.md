# Phase 07 (Part 2) — Subsection B: Workflow Triggers & Security Implications

## 7.2 Complete Trigger Matrix

| Trigger | Fires When | Classic Use | Security Risk |
| :--- | :--- | :--- | :--- |
| **`push`** | Commit pushed to matching branch/tag | Build, publish image on `main`/`v*` | Low–Medium (trusted write access) |
| **`pull_request`** | PR opened/updated/reopened | CI tests, lint, plan (read-only token, **no secrets for forks!**) | Low (runs **merged PR commit** safely sandboxed) |
| **`pull_request_target`** | PR event, running **base-branch workflow** | Label PRs, comment welcome message | **CRITICAL ("pwn request")** — holds **write token & secrets**! |
| **`workflow_dispatch`** | Manual UI / API trigger with typed `inputs:` | Hotfix deploys, rollbacks, ad-hoc evals | Guard via Environment approvals |
| **`schedule`** | Cron (UTC; **not exact-to-the-second!**) | Nightly CVE scans, ML drift checks, Dependabot | Can drop during heavy load |
| **`release`** | GitHub Release published/prereleased | Publish packages, deploy prod tag | Verify Tag Ruleset protection! |
| **`workflow_call`** | Called by another workflow (reusable!) | Enterprise shared CI templates | Pin callee ref/SHA |
| **`workflow_run`** | After another workflow completes | Follow-up comment/deploy after untrusted PR CI | **High** if blindly extracting untrusted artifacts/code! |
| **`repository_dispatch`** | External webhook/API event | Cross-repo GitOps promotion | Restrict token scope & validate payload |

### The "Pwn Request" Exploit (`pull_request_target` + Checkout)

```mermaid
flowchart LR
    ATK["External Fork PR (malicious pom.xml / build script)"] --> PRT["pull_request_target (BASE token = write + SECRETS exposed!)"]
    PRT -- "UNSAFE checkout of head.sha (blocked by checkout@v7 default!)" --> RCE["Attacker code steals secrets / pushes to main!"]
    PRT -- "SAFE: actions/checkout@v7 default (refuses fork PR code!)" --> OK["Safe metadata-only check OR isolated workflow"]
```

> **2026 Security Guarantee:** `actions/checkout@v7` **refuses by default** to check out untrusted fork PR code inside `pull_request_target` or `workflow_run` unless someone explicitly adds `allow-unsafe-pr-checkout: true`—never bypass it!

### Branch, Path, Tag Filters & Conditionals

```yaml
on:
  push:
    branches: [main, "release/*"]
    tags: ["v*"]
    paths: ["services/orders/**", "pom.xml"]
    paths-ignore: ["**/*.md", "docs/**"]
```
- **Tip:** Never pair `paths:` filters with a **required Ruleset status check**, or PRs touching only `README.md` sit stuck "Expected — Waiting for status to be reported"! Instead, add a tiny summary aggregator job that always runs (`if: always()`).
- Use `if: github.event_name == 'push' && github.ref == 'refs/heads/main'` to skip publish/deploy steps on PRs.
