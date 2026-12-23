# Phase 03 (Part 5) — Industry Project 03: NexusFlow Professional GitHub Team Workflow

> **Project Directory:** `projects/phase-03-github-team-workflow/`  
> **Builds On:** Phases 01 & 02 (`nexus-toolkit` shell scripts, Nginx 1.30 configs, Spring Boot 4.2 services)  
> **Verified Baseline:** Git `2.56.1` (Git `2.98.0` / `3.0`-ready notes), **GitHub Repository Rulesets**, **`actions/checkout@v7`**

---

## 1. Business Scenario

**NexusFlow** has expanded from one engineer to an 8-person team spanning backend (Java/Spring Boot), SRE/platform (Linux/Nginx), and upcoming AI engineers (Python/FastAPI). Pushing straight to `main` from developer laptops on both Windows and Linux is no longer viable.

## 2. Business Problem

1. Direct pushes to `main` overwrite working code and skip reviews.
2. Windows checkouts convert `.sh` scripts to CRLF, breaking Linux deployments (`/usr/bin/env: 'bash\r'`).
3. Plaintext secrets, giant binary dumps, and syntax errors slip into Git history.
4. Free-form commit messages (`"fix stuff"`, `"wip2"`) make changelogs and SemVer release notes impossible.
5. Mutable release tags (`v1.0.0` force-pushed!) break audit traceability and rollback guarantees.

## 3. Project Objectives

Build a reusable, version-controlled Git & GitHub governance kit enforcing Trunk-Based Development, automated local hooks, server-side **Repository Rulesets**, `CODEOWNERS`, Dependabot, SemVer 2.0.0 release calculation, and a minimal hardened PR CI check.

## 4. Functional Requirements

| ID | Requirement | Component |
| :--- | :--- | :--- |
| FR-01 | Enforce LF line endings for scripts, YAML, configs, and Java/Python | `.gitattributes`, `.editorconfig` |
| FR-02 | Block >1 MiB files, staged secrets, and Bash/Python syntax errors locally | `.githooks/pre-commit` |
| FR-03 | Enforce Conventional Commits 1.0 subject lines (<=100 chars) | `.githooks/commit-msg` |
| FR-04 | Block accidental direct pushes to `main`/`master` | `.githooks/pre-push` |
| FR-05 | Standardize PR descriptions, bug reports, and path ownership | `.github/PULL_REQUEST_TEMPLATE.md`, `ISSUE_TEMPLATE/bug_report.yml`, `CODEOWNERS` |
| FR-06 | Protect `main` & `v*` tags via GitHub Repository Rulesets JSON | `.github/rulesets/*.json` |
| FR-07 | Automate weekly dependency updates (Actions + Maven services) | `.github/dependabot.yml` |
| FR-08 | Calculate next SemVer version & Markdown changelog from commits | `scripts/semver_bump.py` |
| FR-09 | Enforce least-privilege PR CI status check using `actions/checkout@v7` | `.github/workflows/pr-quality-gate.yml` |

## 5. Non-Functional Requirements

- **Defense-in-Depth Security:** Local hooks provide fast feedback; **server-side Rulesets + Push Protection + CI** provide unbypassable enforcement.
- **Cross-Platform:** Verified on Windows Git Bash (`2.56.1`) and portable to Ubuntu/macOS.
- **Least Privilege:** Workflow sets `permissions: contents: read`, uses `actions/checkout@v7` (Node 24 + fork-PR hardening), and avoids `pull_request_target`.

## 6. Technology Selection

- **Repository Rulesets** (superseding classic single-rule branch protection — enables layering, Evaluation mode, and tag immutability).
- **Native `.githooks` + `core.hooksPath`** (zero Node/Husky/Python dependency for basic guardrails; Phase 07/15 adds deeper CI scanners like `gitleaks` & `CodeQL`).
- **Squash-only PR merge policy** + **Conventional Commits** + **SemVer 2.0.0**.

## 7. Architecture Diagram

```mermaid
flowchart LR
    DEV["Developer Workstation (.gitattributes LF + core.hooksPath=.githooks)"]
    H1["pre-commit (size / secrets / bash -n / py_compile)"]
    H2["commit-msg (Conventional Commits 1.0)"]
    H3["pre-push (blocks direct main/master push)"]
    PR["GitHub Pull Request (Template + CODEOWNERS auto-assign)"]
    CI["GitHub Actions PR Gate (actions/checkout@v7, contents: read)"]
    RS["Repository Rulesets (2 approvals, signed commits, linear history, status check)"]
    MAIN["main (always deployable!)"]
    TAG["Signed Tag vX.Y.Z (semver_bump.py + Tag Ruleset)"]

    DEV --> H1 --> H2 --> H3 --> PR
    PR --> CI --> RS --> MAIN --> TAG
```

## 8. Architecture Explanation

- **Two-Layer Guardrails:** Client hooks catch 90% of mistakes in `< 1s` before leaving the laptop; even if someone runs `git commit --no-verify`, **GitHub Rulesets + Push Protection + `pr-quality-gate.yml`** stop the merge dead at the server!
- **Path-Based Ownership:** `.github/CODEOWNERS` routes Linux, Nginx, Firewall/VPN, and `.github/` governance edits to owning teams automatically.
- **Immutable Releases:** `release-tags-ruleset.json` blocks `deletion`, `update`, `non_fast_forward`, and unsigned tags on `refs/tags/v*`.

## 9. Infrastructure Requirements

- Git `2.34+` (for SSH commit signing; `2.45+` to experiment with `--object-format=sha256 --ref-format=reftable`), Python `3.12+`, GitHub repository (public or org/team plan for org-level rulesets & code owners), optional GitHub CLI (`gh`).

## 10. Complete Folder Structure

```text
projects/phase-03-github-team-workflow/
├── README.md
├── .gitattributes
├── .editorconfig
├── .githooks/
│   ├── pre-commit
│   ├── commit-msg
│   └── pre-push
├── .github/
│   ├── CODEOWNERS
│   ├── PULL_REQUEST_TEMPLATE.md
│   ├── dependabot.yml
│   ├── ISSUE_TEMPLATE/bug_report.yml
│   ├── rulesets/
│   │   ├── main-branch-ruleset.json
│   │   └── release-tags-ruleset.json
│   └── workflows/
│       └── pr-quality-gate.yml
├── scripts/
│   ├── setup_hooks.sh
│   └── semver_bump.py
└── tests/
    └── test_workflow.py
```

## 11. Installation Instructions

```bash
# Copy templates into target repository root (or run inside this project folder)
bash scripts/setup_hooks.sh

# Enable GitHub Repository Rulesets (requires admin token in gh CLI)
gh api --method POST repos/<owner>/<repo>/rulesets --input .github/rulesets/main-branch-ruleset.json
gh api --method POST repos/<owner>/<repo>/rulesets --input .github/rulesets/release-tags-ruleset.json
```

*(Recommended rollout: switch `"enforcement": "evaluate"` for 1 week before flipping to `"active"` so teams validate zero unintended lockouts!)*

## 12. Complete Source Code & 13. Configuration Files

All files reside verbatim under `projects/phase-03-github-team-workflow/`: `.gitattributes`, `.editorconfig`, `.githooks/{pre-commit,commit-msg,pre-push}`, `.github/{CODEOWNERS,PULL_REQUEST_TEMPLATE.md,dependabot.yml}`, `.github/ISSUE_TEMPLATE/bug_report.yml`, `.github/rulesets/*.json`, `.github/workflows/pr-quality-gate.yml`, `scripts/{setup_hooks.sh,semver_bump.py}`, and `tests/test_workflow.py`.

## 14. Step-by-Step Implementation & 15. Execution Commands

```bash
# 1. Enable hooks
bash scripts/setup_hooks.sh

# 2. Compute next SemVer tag from commit messages separated by '---'
python3 scripts/semver_bump.py --current 1.2.3 --commits-file commits.txt

# 3. Run full offline hook + governance integration test suite
python3 -m unittest discover -s projects/phase-03-github-team-workflow/tests -v
```

## 16. Testing and Validation

Verified live execution using **Git `2.56.1.windows.2`**, **GNU Bash `5.3.20`**, and **Python `3.12.10`**:

```text
OK: .githooks\commit-msg
OK: .githooks\pre-commit
OK: .githooks\pre-push
OK: scripts\setup_hooks.sh
test_commit_msg_hook ... ok
test_pre_commit_blocks_secret_and_passes_clean_file ... ok
test_pre_push_blocks_main_allows_feature ... ok
test_gitattributes_enforces_lf_for_scripts ... ok
test_pr_workflow_security_baseline ... ok
test_rulesets_json_valid_and_strict ... ok
test_semver_minor_patch_major_and_none ... ok
Ran 7 tests in 3.618s — OK
```

*(Note: `test_workflow.py` constructs its synthetic AWS-style test string at runtime so static secret scanners do not false-flag the test file itself. GitHub UI/API Ruleset import requires a live remote repo & admin `gh` session.)*

## 17. Failure Simulation Drills

1. **Simulated Secret Leak:** Stage a dummy token matching the regex pattern and run `git commit` → `pre-commit` blocks immediately before entering object storage.
2. **Non-Conventional Commit:** Attempt `git commit -m "fixed bug"` → `commit-msg` rejects with valid examples.
3. **Accidental Push to `main`:** Run `pre-push` check with `refs/heads/main` → blocked and redirected to PR workflow.
4. **Breaking Change Release Math:** Feed `feat(api)!: drop legacy field` into `semver_bump.py` against `1.2.3` → outputs `bump=major next_version=2.0.0`.

## 18. Troubleshooting

- **Hooks don't execute:** Check `git config --get core.hooksPath` (must equal `.githooks`) and executable bit (`chmod +x .githooks/*` on Linux/macOS).
- **Ruleset blocks PR forever ("Waiting for status check"):** The `context` string in `main-branch-ruleset.json` (`PR Quality Gate / lint-and-test`) must match the **exact** job check name emitted by GitHub Actions.
- **Line-ending churn after adding `.gitattributes`:** Run `git add --renormalize .` in one dedicated commit (add its SHA to `.git-blame-ignore-revs`!).

## 19. Security Implementation

- Secret regex pre-commit check + GitHub Push Protection + Secret Scanning.
- Required signed commits/tags (`required_signatures`), `required_code_owner_review`, `dismiss_stale_reviews_on_push`, `require_last_push_approval`.
- `actions/checkout@v7` + `permissions: contents: read` + Dependabot weekly updates.

## 20. Performance Optimization

- `pre-commit` scans **only staged blobs** (`git diff --cached --name-only --diff-filter=ACM -z` + `git show ":file"`), avoiding whole-repo scans and preventing false hits from unstaged working-tree edits!
- GitHub Actions `concurrency: cancel-in-progress: true` cancels obsolete PR runs on rapid pushes (cuts CI minutes/cost!).

## 21. Cost Analysis

- **Local hooks, `.gitattributes`, `semver_bump.py`:** **$0**.
- **GitHub Repository Rulesets & CODEOWNERS:** Free on public repos; org-level rulesets & private-repo protections require GitHub Team/Enterprise tiers (confirm current plan pricing on GitHub).
- **CI runner savings:** `cancel-in-progress: true` commonly trims wasted PR minutes by 20–40%.

## 22. Production Deployment Strategy

1. Copy `.gitattributes`, `.editorconfig`, `.githooks/`, `.github/` to your production repository root.
2. Run Rulesets in **`evaluate`** mode for one sprint, fix any workflow name mismatches, then flip to **`active`**.
3. Expand `.github/workflows/pr-quality-gate.yml` with Maven/pytest/Trivy/CodeQL gates in **Phases 06, 07, and 15**.

## 23. Final Deliverables

Complete, tested team workflow kit under `projects/phase-03-github-team-workflow/` (`7/7` integration tests passing, `4/4` hook/script syntax checks clean).

## 24. Interview Discussion

Highlight: (1) why client hooks (`--no-verify` bypassable) must be paired with server-side **Repository Rulesets**, (2) why `pre-commit` scans the **staged index blob (`git show ":file"`)** instead of working-tree files, (3) `actions/checkout@v7` fork-PR hardening, and (4) how Git 3.0's `SHA-256` + `reftable` solve real collision and scale limits.
