# Phase 03 (Part 6) — Practical Exercises and Interview Preparation

## 3.16 Hands-On Practical Exercises (Section H)

### Beginner Exercises
1. **Inspect Git Objects:** Run `git cat-file -t`, `git cat-file -p HEAD`, and `git ls-tree HEAD` inside a test repo. Draw the `commit → tree → blob` links and prove two identical files share the **exact same blob hash**.
2. **Test Modern Git 3.0 Defaults Today:** Run `git init --object-format=sha256 --ref-format=reftable /tmp/git3-lab`, create a commit, inspect the 64-character SHA-256 commit ID and `.git/reftable/` directory!
3. **Interactive Staging (`git add -p`):** Make two unrelated edits inside one file, stage only the first hunk using `git add -p`, commit it cleanly, and confirm the second edit remains unstaged.
4. **Annotated vs. Lightweight Tags:** Create one lightweight tag and one annotated tag; inspect both with `git cat-file -t` and `git show`.

### Intermediate Exercises
5. **Interactive Rebase Cleanup:** Create 4 sloppy commits (`wip`, `typo`, `fix`, `add feature`) on a feature branch, squash/reword into 1 clean Conventional Commit via `git rebase -i HEAD~4`, and explain why `--force-with-lease` beats `--force`.
6. **Conflict Resolution with `zdiff3` & `rerere`:** Enable `merge.conflictstyle=zdiff3` and `rerere.enabled=true`, create a deliberate conflict between two branches, inspect the 3-way ancestor block (`|||||||`), resolve, abort/redo once, and watch `rerere` auto-apply your prior resolution.
7. **Cherry-Pick Hotfix Backport:** Create `release/1.0`, commit a bug fix on `main`, backport solely that fix using `git cherry-pick -x <sha>`, and verify provenance in `git log -1`.
8. **Enable Project 03 Hooks Locally:** Run `projects/phase-03-github-team-workflow/tests/test_workflow.py`, then add a new `pre-commit` rule rejecting `TODO_BLOCKER` comments and add a matching unittest case!

### Advanced Exercises
9. **Reflog Rescue Drill:** Create a commit on a feature branch, delete the branch forcefully (`git branch -D`) or run `git reset --hard HEAD~2`, recover the "lost" commit via `git reflog`, and create a rescue branch pointing to it.
10. **SSH Commit Signing End-to-End:** Configure `gpg.format=ssh` with your Ed25519 key, sign a commit and annotated tag, create an `allowed_signers` file, and verify locally with `git log --show-signature -1`!
11. **Automated SemVer Changelog Pipeline:** Feed a real `git log v1.0.0..HEAD --format=%B%n---` export into `projects/phase-03-github-team-workflow/scripts/semver_bump.py` and verify `MAJOR/MINOR/PATCH` calculation.
12. **Ruleset Rollout Drill (GitHub Test Repo):** Import `main-branch-ruleset.json` in `evaluate` mode on a throwaway GitHub repo, open a test PR with a non-owner account and failing check, inspect Rule Insights, then promote to `active`.

---

## 3.17 Interview Preparation (Section I)

### Fundamental Questions
**Q1. What are Git's four internal object types?**  
*Answer:* `blob` (raw file contents, no filename/permissions), `tree` (directory entries mapping mode+name to blobs/subtrees), `commit` (root tree hash, parent commit hash(es), author/committer, message, optional signature), and `tag` (annotated immutable tag object with tagger metadata and message).

**Q2. How does a Git branch work internally, and why is branching instant?**  
*Answer:* A branch is simply a tiny mutable reference pointer (41-byte SHA-1 or 65-byte SHA-256 text file under `.git/refs/heads/`, or an entry in the `reftable` backend) pointing to a tip commit—no file copying occurs!

**Q3. Contrast `git fetch` vs. `git pull`.**  
*Answer:* `git fetch` downloads new objects and updates remote-tracking refs (`origin/main`) safely without touching your working tree or local branch. `git pull` is `fetch` + `merge` (or `rebase`), which can surprise you with unintended merge commits—configure `pull.ff only` or `pull.rebase true`.

### Intermediate Questions
**Q4. Explain fast-forward vs. 3-way merge vs. squash merge vs. rebase.**  
*Answer:* Fast-forward moves the branch pointer forward linearly when there is no divergence. 3-way merge creates a 2-parent merge commit preserving branch topology. Squash merge collapses a PR into 1 clean commit on `main` (great for clean history & 1-commit `git revert`). Rebase replays commits onto a new base, producing new hashes and a linear DAG.

**Q5. Why must you use `git push --force-with-lease` instead of `--force`?**  
*Answer:* `--force` unconditionally overwrites the remote branch, silently wiping out teammates' commits pushed since your last fetch. `--force-with-lease` succeeds **only** if the remote ref still matches the exact commit your local tracking ref expects—otherwise it aborts safely!

**Q6. What is the advantage of GitHub Repository Rulesets over classic branch protection?**  
*Answer:* Rulesets support **multi-rule layering** (strictest combination wins), **tag protection** (`refs/tags/v*`), **`evaluate` dry-run mode**, org-wide policy enforcement, granular team/App bypass controls, and push rulesets (blocking oversized/disallowed paths before merge).

**Q7. Why did `pre-commit` fail to protect secrets in a security audit?**  
*Answer:* Client-side Git hooks run on developer machines and are trivially bypassed (`git commit --no-verify`, fresh clones without `core.hooksPath`, web UI edits). Treat hooks as **UX ergonomics**; enforce security via **server-side Push Protection, Secret Scanning, CI scanners, and Repository Rulesets**.

### Advanced & Security Questions
**Q8. What major defaults change in upcoming Git 3.0 (prepared by Git 2.98.0)?**  
*Answer:* Three defaults shift for newly initialized repos: **SHA-256** object IDs (replacing SHA-1), the **`reftable`** ref backend (eliminating case-insensitive branch collisions and scaling massive ref counts), and default branch **`main`**.

**Q9. What security flaw does `actions/checkout@v7` block by default?**  
*Answer:* **"Pwn request"** supply-chain attacks where workflows triggered by `pull_request_target` or `workflow_run` run with base-repo write tokens/secrets while checking out untrusted fork PR code. `actions/checkout@v7` (Node 24 runtime) refuses to check out fork PR refs under those triggers unless explicitly opted in via `allow-unsafe-pr-checkout: true`.

**Q10. A developer accidentally committed and pushed an AWS secret key to `main`. List the exact remediation order.**  
*Answer:* **(1) Immediately rotate/revoke the key in AWS IAM** (assume bots scraped it within seconds!). **(2)** Audit CloudTrail for unauthorized usage. **(3)** Remove from HEAD in a normal PR (and optionally rewrite history via `git filter-repo` only after team coordination if required by compliance). **(4)** Enable GitHub Push Protection + pre-commit hook + switch to short-lived **OIDC** federation (Phase 07!).

### Scenario-Based & Troubleshooting Questions
**Q11. Scenario: A teammate accidentally ran `git reset --hard HEAD~3` before pushing. Is their work gone?**  
*Answer:* **No!** Committed snapshots remain inside `.git/objects` and referenced by **`git reflog`** (usually 30–90 days until `git gc` expires them). Recover with `git reflog`, spot the pre-reset commit hash, and run `git branch recovery <sha>` (or `git reset --hard <sha>`). *(Note: unstaged working-tree edits that were NEVER committed cannot be rescued by reflog!)*

**Q12. Scenario: A bash script committed on Windows fails on Ubuntu CI with `/usr/bin/env: 'bash\r': No such file or directory`. Why and how do you fix it permanently?**  
*Answer:* Windows checked out/saved the file with CRLF (`\r\n`) endings; the Linux kernel passes `bash\r` to `env`. Fix permanently by committing `.gitattributes` (`*.sh text eol=lf`), running `git add --renormalize .`, and adding the normalize commit SHA to `.git-blame-ignore-revs`.

**Q13. Scenario: Why shouldn't an AI team commit a 2 GB `.safetensors` model file or 500 MB training CSV into Git?**  
*Answer:* Git clones entire history blobs—every developer and CI runner downloads 2 GB per change, bloating `.git/` exponentially and hitting GitHub's hard 100 MB file limit. Keep **code, schemas, configs, prompts, and hash pointers** in Git; store datasets/weights in **S3/object storage, DVC, or Hugging Face Hub** (Phase 16).

**Q14. Scenario: `main` breaks intermittently even though every PR individually passed CI before merging. How do you eliminate this?**  
*Answer:* Enable **strict status checks ("require branches to be up to date")** for small teams, or **GitHub Merge Queue** for larger teams—Merge Queue speculatively tests PRs *combined* on top of the queued `main` before advancing the ref!

### Architecture Design Question
**Q15. Design the Git & GitHub strategy for a 60-engineer organization building Spring Boot microservices, a React UI, Terraform modules, and FastAPI/ML services.**  
*Answer:* (1) **Repo layout:** Domain-grouped polyrepos or structured monorepo with path-filtered CI + partial clone (`--filter=blob:none`). (2) **Branching:** Trunk-Based Development + feature flags + squash-merge Conventional Commits + automated SemVer releases/changelogs (`release/*` branches only for strict LTS customer contracts). (3) **Governance:** Org-level Repository Rulesets (2 approvals, `CODEOWNERS` for prod/IAM/infra, required CI checks, Merge Queue, signed commits & immutable `v*` tag rulesets), Push Protection + Dependabot + `actions/checkout@v7`+. (4) **Data/AI boundary:** Strict 1 MiB–5 MiB file-size guardrails; datasets/models tracked externally via DVC/MLflow/S3; evaluation configs and prompt templates versioned right alongside code.
