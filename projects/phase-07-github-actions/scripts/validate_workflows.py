#!/usr/bin/env python3
"""Offline security & policy linter for GitHub Actions workflows (zero external deps)."""

from __future__ import annotations

import re
import sys
from pathlib import Path

UNTRUSTED_EXPR_RE = re.compile(
    r"\$\{\{\s*github\.event\.(pull_request\.title|pull_request\.body|issue\.title|issue\.body|comment\.body|head_commit\.message)"
)


def lint_workflow_text(text: str, name: str) -> list[str]:
    errors: list[str] = []
    if "permissions:" not in text:
        errors.append(f"{name}: missing top-level least-privilege 'permissions:'")
    if "concurrency:" not in text:
        errors.append(f"{name}: missing 'concurrency:' control")
    if "::set-output" in text:
        errors.append(f"{name}: uses deprecated '::set-output' — use $GITHUB_OUTPUT")
    if "actions/checkout@v4" in text or "actions/checkout@v3" in text:
        errors.append(f"{name}: outdated actions/checkout — upgrade to @v7 (or SHA pin)")
    if "pull_request_target" in text and "allow-unsafe-pr-checkout: true" in text:
        errors.append(f"{name}: unsafe fork checkout enabled under pull_request_target!")
    if "AWS_SECRET_ACCESS_KEY" in text:
        errors.append(f"{name}: static AWS_SECRET_ACCESS_KEY detected — use OIDC!")

    # Detect untrusted github.event.* interpolated directly inside run: blocks
    lines = text.splitlines()
    in_run = False
    run_indent = 0
    for i, ln in enumerate(lines, start=1):
        stripped = ln.lstrip()
        indent = len(ln) - len(stripped)
        if re.match(r"^(?:-\s+)?run:\s*", stripped):
            in_run = True
            run_indent = indent
            if UNTRUSTED_EXPR_RE.search(stripped):
                errors.append(f"{name}:{i}: script injection risk — pass untrusted input via env:")
            continue
        if in_run:
            if stripped and indent <= run_indent:
                in_run = False
            elif UNTRUSTED_EXPR_RE.search(ln):
                errors.append(f"{name}:{i}: script injection risk inside run block — pass via env:")

    return errors


def validate_all(root: Path) -> list[str]:
    errs: list[str] = []
    wfs = sorted((root / "workflows").glob("*.yml"))
    if len(wfs) != 8:
        errs.append(f"Expected 8 practical project workflows, found {len(wfs)}")
    for wf in wfs:
        errs.extend(lint_workflow_text(wf.read_text(encoding="utf-8"), wf.name))
    return errs


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    errs = validate_all(root)
    if errs:
        print("FAILED GitHub Actions security lint:", file=sys.stderr)
        for e in errs:
            print(f"  - {e}", file=sys.stderr)
        return 1
    print("OK: All 8 GitHub Actions workflows passed least-privilege, injection, OIDC, and v7 checks.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
