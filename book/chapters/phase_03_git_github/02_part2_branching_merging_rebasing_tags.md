# Phase 03 (Part 2) — Branching, Merging, Rebasing, Cherry-Picking, Conflicts, and Tags

## 3.3 Branching and Merging (Topics 5–6)

### A. Branches Are Just 41-Byte Ref Pointers

Creating a Git branch does **not** copy files—it writes a single commit hash into `.git/refs/heads/<name>` (or a record inside `reftable`), making branch creation O(1) and virtually free.

```mermaid
flowchart LR
    subgraph FF["Fast-Forward Merge"]
        F1["A"] --> F2["B (main before)"]
        F2 --> F3["C (feature)"]
        F3 -. "main pointer advances" .-> F3
    end

    subgraph M3["3-Way Merge (--no-ff)"]
        M1["A"] --> M2["B (main)"]
        M1 --> M3F["C (feature)"]
        M2 --> MM["M (merge commit, 2 parents)"]
        M3F --> MM
    end

    subgraph SQ["Squash Merge (PR default)"]
        S1["A"] --> S2["B (main)"]
        S2 --> S3["C' (single clean commit = C1+C2+C3)"]
    end
```

| Merge Strategy | Git Command / GitHub Button | History Shape | Best When |
| :--- | :--- | :--- | :--- |
| **Fast-Forward** | `git merge --ff-only feat` | Linear, zero merge commit | Small linear personal branches |
| **3-Way Merge Commit** | `git merge --no-ff feat` | Preserves branch topology + 2-parent merge commit | Release branches / audit trails needing grouped history |
| **Squash & Merge** | `git merge --squash feat` | Linear `main`, 1 Conventional Commit per PR | **Most SaaS/product teams** (keeps `main` clean & `git revert`-friendly!) |
| **Rebase & Merge** | GitHub Rebase merge | Linear `main`, keeps every atomic commit | Disciplined teams writing spotless commits before PR |

## 3.4 Rebasing & Cherry-Picking (Topics 7–8)

### A. Rebase — Rewriting Your Feature Base

`git rebase main` replays your branch's commits **on top of** the latest `main`, creating brand-new commit hashes.

> **The Golden Rule of Rebasing:** **NEVER rebase commits that others have already pulled from a shared branch (`main`, `release/*`).** Rewriting shared history fractures collaborators' DAGs. Rebase only *your own* feature branch, and always push rewritten feature branches with **`--force-with-lease`** (refuses to overwrite if a teammate pushed meanwhile!), **never** bare `--force`.

```bash
# Clean up messy WIP commits before opening a PR (interactive rebase)
git fetch origin
git rebase origin/main
git rebase -i HEAD~3        # pick / reword / squash / fixup / drop
git push --force-with-lease origin feat/order-idempotency
```

### B. Cherry-Picking (Targeted Hotfix Backports)

`git cherry-pick -x <commit-sha>` copies a single fix onto a maintenance branch (e.g., applying a critical security fix from `main` to `release/1.4`) and appends `(cherry picked from commit <sha>)` for audit provenance. Avoid cherry-picking entire feature streams—prefer merges or trunk-based roll-forwards.

## 3.5 Conflict Resolution & Recovery (Topic 9)

With `merge.conflictstyle = zdiff3`, Git displays **three** sections: `<<<<<<< HEAD` (ours), `||||||| base` (common ancestor — makes intent *immediately* obvious!), and `>>>>>>> incoming` (theirs).

```bash
# Safe conflict workflow
git status                               # Identify unmerged files
# Edit markers carefully (resolve semantic logic, not just text!)
git add path/to/resolved_file
git rebase --continue                    # (or `git commit` for merge)

# Bail out cleanly if lost
git merge --abort   # or: git rebase --abort

# Rescue a "deleted" branch or botched rebase via reflog (usually retained 30-90 days!)
git reflog -n 15
git branch rescue-branch HEAD@{3}
```

> **Binary Conflicts (Images, PDFs, ML Weights):** Never try to line-merge binaries! Resolve with `git checkout --ours file` or `--theirs file`, and keep large datasets/model weights **out of Git** (use **DVC / S3 / HF Hub** in Phase 16 — Git slows catastrophically with multi-GB binary blobs!).

## 3.6 Git Tags (Topic 10)

| Type | Command | Stored As | Production Use |
| :--- | :--- | :--- | :--- |
| **Lightweight** | `git tag tmp-check` | Simple pointer (no metadata) | Temporary local bookmarks only |
| **Annotated** | `git tag -a v1.2.0 -m "Release 1.2.0"` | Full immutable tag object (author, date, message) | **All official releases** |
| **Signed Annotated** | `git tag -s v1.2.0 -m "Release 1.2.0"` | Annotated + SSH/GPG signature | Regulated/supply-chain releases (verify via `git tag -v v1.2.0`!) |

Never move or force-push a published release tag (`v1.2.0`)—if a bug exists, publish `v1.2.1`! Protect `v*` tags with a **GitHub Tag Ruleset**.
