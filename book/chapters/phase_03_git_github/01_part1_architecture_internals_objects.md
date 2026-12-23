# Phase 03 — Git, GitHub and Professional Development Workflows

> **Verified Phase 03 Baseline (December 2026):**  
> **Git:** Upstream **2.98.0** (preparing for **Git 3.0** defaults: **SHA-256**, **reftable**, `main`); local validation runner **Git 2.56.1**  
> **GitHub Governance:** **Repository Rulesets** (superseding classic branch protection), Push Protection, `CODEOWNERS`, **`actions/checkout@v7`** (Node 24 + fork-PR hardening)  
> **Phase Project:** `projects/phase-03-github-team-workflow/` — *NexusFlow Professional GitHub Team Workflow*

---

## 3.1 Git Architecture and Internals (Topics 1–2)

### A. Fundamentals

**Git** is a **distributed, content-addressable filesystem** layered with a **Directed Acyclic Graph (DAG)** of immutable snapshots. Unlike legacy centralized VCS tools (Subversion/CVCS) that stored deltas on a single server, every developer clone holds the **entire verifiable repository history** locally—making branching, diffing, committing, and offline work near-instant.

**The Three Core Guarantees:**
1. **Integrity:** Every object's ID is a cryptographic hash of its type, size, and content (`SHA-1` legacy 40-hex; **`SHA-256` 64-hex** opt-in since Git 2.29 and default in upcoming **Git 3.0**!). Flip a single bit and the hash breaks.
2. **Immutability:** You never "edit" a commit—amend/rebase/cherry-pick create **new** commit objects; old ones linger until garbage collection (`git gc`, protected by `reflog`).
3. **Snapshots, not diffs:** Each commit points to a **tree** referencing the full state of every file (unchanged files reuse identical `blob` hashes—zero duplication!).

### B. Internal Object Store & `.git/` Architecture

```mermaid
flowchart TB
    subgraph W["Four Logical Areas"]
        WD["Working Directory (Checked-out Files)"]
        IDX["Staging Area / Index (.git/index)"]
        LOC["Local Repository (.git/objects + refs)"]
        REM["Remote Repository (origin on GitHub)"]
        WD -- "git add" --> IDX
        IDX -- "git commit" --> LOC
        LOC -- "git push" --> REM
        REM -- "git fetch / pull" --> LOC
        LOC -- "git switch / restore" --> WD
    end

    subgraph DAG["Immutable Object Graph (.git/objects)"]
        HEAD["HEAD -> refs/heads/main"]
        C2["Commit 2 (parent=C1, author, msg)"]
        C1["Commit 1 (parent=none, author, msg)"]
        T2["Tree (root directory snapshot)"]
        B1["Blob: app.yml (unchanged! reused)"]
        B2["Blob: OrderService.java (v2)"]
        TAG["Annotated Tag v1.0.0 (tagger, msg, GPG/SSH sig)"]
        HEAD --> C2
        TAG --> C2
        C2 --> C1
        C2 --> T2
        T2 --> B1
        T2 --> B2
    end
```

**Four Git Object Types:**
- **`blob`:** Raw file bytes (no filename, no permissions!).
- **`tree`:** Directory listing mapping `mode + name → blob/tree hash`.
- **`commit`:** Pointer to root `tree`, zero/one/more parent commit hashes, author/committer + timestamp, message, and optional signature.
- **`tag`:** Annotated tag object pointing to a commit (with tagger metadata, message, and optional signature).

> **Modern Shift — Approaching Git 3.0 (Git 2.98.0 Baseline, Dec 2026):**  
> Upstream Git is finalizing three historic default transitions for **Git 3.0**—all testable today on Git 2.45+ (including local 2.56.1):
> - **SHA-256 object format** (replaces collision-weakened SHA-1).
> - **`reftable` reference backend** (replaces loose `refs/heads/*` files and `packed-refs`, fixing Windows/macOS case-insensitive branch collisions like `Feature/A` vs `feature/a` and accelerating repos with tens of thousands of refs!).
> - **Default branch `main`** (replacing `master`).
> ```bash
> git init --object-format=sha256 --ref-format=reftable my-modern-repo
> ```

### C. Inspecting Git Internals Live

```bash
# Inspect HEAD, latest commit object, root tree, and reflog safety net
cat .git/HEAD
git cat-file -t HEAD
git cat-file -p HEAD
git ls-tree HEAD
git reflog -n 10
```

---

## 3.2 Working Directory, Staging Area, and Commits (Topics 3–4)

### A. Why the Staging Area (`index`) Exists

The staging area lets you craft **clean, atomic commits** (one logical change per commit) even when your working tree holds two unrelated edits plus temporary debug prints:
- `git add -p` interactively stages **individual hunks** inside the same file.
- `git restore --staged <file>` unstages cleanly without losing working-tree edits.
- `git restore <file>` discards unstaged working-tree edits *(destructive—cannot be recovered via reflog!)*.

### C. Atomic Commits, Conventional Commits 1.0 & Commit Signing

**Conventional Commits Format:** `<type>[optional scope][!]: <description>`
- `feat(orders): add idempotency key validation` → bumps **`MINOR`**
- `fix(nginx): overwrite RFC 7239 Forwarded header` → bumps **`PATCH`**
- `feat(api)!: change /orders response envelope` (or footer `BREAKING CHANGE:`) → bumps **`MAJOR`**
- `docs:`, `test:`, `refactor:`, `perf:`, `ci:`, `build:`, `chore:`, `revert:`

**SSH Commit Signing (Simpler Than GPG — Reuses Phase 01 Ed25519 Key!):**
```bash
# Configure global hygiene + SSH commit signing (Git 2.34+)
git config --global init.defaultBranch main
git config --global pull.ff only                 # Prevent accidental surprise merge commits on pull!
git config --global fetch.prune true               # Auto-clean deleted remote tracking refs
git config --global merge.conflictstyle zdiff3     # Show base + ours + theirs during conflicts!
git config --global rerere.enabled true            # Remember repeated conflict resolutions
git config --global gpg.format ssh
git config --global user.signingkey ~/.ssh/id_ed25519_nexus.pub
git config --global commit.gpgsign true
```

> **Windows + Linux Cross-Platform Hygiene (`.gitattributes`):**  
> Never let Windows checkouts silently convert `.sh` scripts to CRLF (`\r\n`)—Linux fails immediately with `/usr/bin/env: 'bash\r': No such file or directory`. Commit a `.gitattributes` file (`*.sh text eol=lf`, `Dockerfile text eol=lf`, `Makefile text eol=lf`) to guarantee Unix line endings everywhere!
