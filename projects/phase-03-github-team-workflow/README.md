# NexusFlow Team GitHub Workflow — Phase 03 Project

Drop-in team governance kit providing cross-platform `.gitattributes` (LF enforcement), `.editorconfig`, version-controlled `.githooks` (`pre-commit`, `commit-msg`, `pre-push`), GitHub PR/Issue templates, `CODEOWNERS`, Dependabot, **Repository Rulesets** JSON definitions, a SemVer 2.0.0 bump/changelog script, and a minimal PR quality gate using **`actions/checkout@v7`**.

## Quick Verification
```bash
python -m unittest discover -s tests -v
```
Enable hooks in a target repository:
```bash
bash scripts/setup_hooks.sh
```
Import Rulesets via GitHub CLI (`gh` authenticated as repo/org admin):
```bash
gh api --method POST repos/<owner>/<repo>/rulesets --input .github/rulesets/main-branch-ruleset.json
gh api --method POST repos/<owner>/<repo>/rulesets --input .github/rulesets/release-tags-ruleset.json
```
