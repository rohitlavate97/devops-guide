#!/usr/bin/env python3
"""Compute the next SemVer 2.0.0 version and changelog section from Conventional Commits.

Usage:
    python scripts/semver_bump.py --current 1.4.2 --commits-file commits.txt
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

SEMVER_RE = re.compile(r"^v?(\d+)\.(\d+)\.(\d+)$")
CONV_RE = re.compile(r"^(feat|fix|docs|style|refactor|perf|test|build|ci|chore|revert)(\([^)]+\))?(!)?:\s*(.+)$")


def parse_version(raw: str) -> tuple[int, int, int]:
    m = SEMVER_RE.match(raw.strip())
    if not m:
        raise ValueError(f"Invalid SemVer version: {raw!r}")
    return int(m.group(1)), int(m.group(2)), int(m.group(3))


def compute_next_version(current: str, messages: list[str]) -> tuple[str, str, dict[str, list[str]]]:
    major, minor, patch = parse_version(current)
    bump = "none"
    buckets: dict[str, list[str]] = {"breaking": [], "feat": [], "fix": [], "other": []}

    for raw in messages:
        lines = [ln.strip() for ln in raw.strip().splitlines() if ln.strip()]
        if not lines:
            continue
        subject = lines[0]
        body = "\n".join(lines[1:])
        m = CONV_RE.match(subject)
        if not m:
            buckets["other"].append(subject)
            continue
        ctype, _scope, bang, desc = m.groups()
        is_breaking = bool(bang) or ("BREAKING CHANGE:" in body) or ("BREAKING-CHANGE:" in body)
        if is_breaking:
            bump = "major"
            buckets["breaking"].append(subject)
        elif ctype == "feat":
            if bump != "major":
                bump = "minor"
            buckets["feat"].append(subject)
        elif ctype in ("fix", "perf"):
            if bump == "none":
                bump = "patch"
            buckets["fix"].append(subject)
        else:
            buckets["other"].append(subject)

    if bump == "major":
        major, minor, patch = major + 1, 0, 0
    elif bump == "minor":
        minor, patch = minor + 1, 0
    elif bump == "patch":
        patch += 1

    return f"{major}.{minor}.{patch}", bump, buckets


def render_changelog(version: str, buckets: dict[str, list[str]]) -> str:
    sections = [
        ("Breaking Changes", buckets["breaking"]),
        ("Features", buckets["feat"]),
        ("Fixes & Performance", buckets["fix"]),
    ]
    out = [f"## v{version}"]
    for title, items in sections:
        if items:
            out.append(f"\n### {title}")
            for item in items:
                out.append(f"- {item}")
    return "\n".join(out) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--current", required=True, help="Current version (e.g., 1.2.3)")
    parser.add_argument("--commits-file", required=True, help="File with commits separated by '---'")
    args = parser.parse_args()

    raw_text = Path(args.commits_file).read_text(encoding="utf-8")
    messages = [chunk.strip() for chunk in raw_text.split("\n---\n") if chunk.strip()]
    next_ver, bump, buckets = compute_next_version(args.current, messages)
    print(f"bump={bump} next_version={next_ver}")
    print(render_changelog(next_ver, buckets))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
