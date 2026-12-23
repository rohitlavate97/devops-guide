#!/usr/bin/env python3
"""Assemble all modular book chapters into ONE consolidated master Markdown file
and generate a clickable Table of Contents and structural validation report.

Usage:
    python book/scripts/build_master.py
"""

from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

BOOK_ROOT = Path(__file__).resolve().parent.parent
STATE_FILE = BOOK_ROOT / "BOOK_STATE.json"
MASTER_DIR = BOOK_ROOT / "master"
MASTER_FILE = MASTER_DIR / "Modern_DevOps_Software_AI_Engineering_Master.md"
TOC_FILE = MASTER_DIR / "TOC_AND_INDEX.md"

HEADING_RE = re.compile(r"^(#{1,3})\s+(.*?)\s*$")
FENCE_RE = re.compile(r"^(`{3,}|~{3,})(.*)$")


def github_slug(text: str, seen: Counter[str]) -> str:
    """Produce GitHub-style heading anchor slug with deduplication."""
    cleaned = re.sub(r"`([^`]+)`", r"\1", text)
    cleaned = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", cleaned)
    cleaned = cleaned.strip().lower()
    cleaned = re.sub(r"[^\w\s-]", "", cleaned, flags=re.UNICODE)
    cleaned = re.sub(r"\s+", "-", cleaned)
    cleaned = re.sub(r"-+", "-", cleaned).strip("-")
    if not cleaned:
        cleaned = "section"
    count = seen[cleaned]
    seen[cleaned] += 1
    return cleaned if count == 0 else f"{cleaned}-{count}"


def extract_toc_and_validate(markdown_text: str) -> tuple[str, dict[str, int]]:
    """Extract H1-H3 TOC entries outside code fences and validate structure."""
    lines = markdown_text.splitlines()
    in_fence = False
    fence_char = ""
    fence_len = 0
    mermaid_count = 0
    code_block_count = 0
    seen_slugs: Counter[str] = Counter()
    toc_lines: list[str] = []
    heading_counts: Counter[int] = Counter()
    unclosed_fence = False

    for line in lines:
        fence_match = FENCE_RE.match(line)
        if fence_match:
            marker, info = fence_match.groups()
            if not in_fence:
                in_fence = True
                fence_char = marker[0]
                fence_len = len(marker)
                code_block_count += 1
                if info.strip().lower().startswith("mermaid"):
                    mermaid_count += 1
            elif marker[0] == fence_char and len(marker) >= fence_len and not info.strip():
                in_fence = False
            continue

        if in_fence:
            continue

        heading_match = HEADING_RE.match(line)
        if heading_match:
            level = len(heading_match.group(1))
            title = heading_match.group(2).strip()
            heading_counts[level] += 1
            slug = github_slug(title, seen_slugs)
            indent = "  " * (level - 1)
            toc_lines.append(f"{indent}- [{title}](#{slug})")

    if in_fence:
        unclosed_fence = True

    words = len(re.findall(r"\S+", markdown_text))
    stats = {
        "lines": len(lines),
        "words": words,
        "h1": heading_counts[1],
        "h2": heading_counts[2],
        "h3": heading_counts[3],
        "code_blocks": code_block_count,
        "mermaid_diagrams": mermaid_count,
        "unclosed_fence": int(unclosed_fence),
    }
    return "\n".join(toc_lines), stats


def build() -> int:
    if not STATE_FILE.exists():
        print(f"ERROR: Missing state file: {STATE_FILE}", file=sys.stderr)
        return 1

    state = json.loads(STATE_FILE.read_text(encoding="utf-8"))
    assembly_order: list[str] = state["assembly_order"]

    front_sections: list[str] = []
    body_sections: list[str] = []
    in_body = False
    missing: list[str] = []

    for entry in assembly_order:
        if entry == "__TOC_PLACEHOLDER__":
            in_body = True
            continue
        file_path = BOOK_ROOT / entry
        if not file_path.exists():
            missing.append(entry)
            continue
        content = file_path.read_text(encoding="utf-8").strip()
        target = body_sections if in_body else front_sections
        target.append(f"<!-- SOURCE: {entry} -->\n\n{content}")

    if missing:
        print("ERROR: Missing chapter files referenced in BOOK_STATE.json:", file=sys.stderr)
        for m in missing:
            print(f"  - {m}", file=sys.stderr)
        return 1

    # Build combined text with temporary TOC placeholder so slugs are calculated
    # strictly in final document order.
    combined_for_toc = "\n\n---\n\n".join(front_sections) + "\n\n---\n\n" + "\n\n---\n\n".join(body_sections)
    toc_entries, stats = extract_toc_and_validate(combined_for_toc)

    if stats["unclosed_fence"]:
        print("ERROR: Unclosed fenced code block detected in assembled Markdown!", file=sys.stderr)
        return 1

    completed = len(state.get("completed_phases", []))
    total = len(state.get("phases", []))
    status_banner = (
        f"# Table of Contents\n\n"
        f"> **Edition:** {state.get('edition', 'draft')}  \n"
        f"> **Completed Phases:** {completed} / {total}  \n"
        f"> **Last Updated:** {state.get('last_updated', 'unknown')}  \n"
        f"> **Final Consolidated PDF Target:** `{state.get('final_pdf_filename')}` "
        f"({'READY' if state.get('final_pdf_ready') else 'NOT YET BUILT — pending Phase 20'})\n\n"
        f"{toc_entries}\n"
    )

    final_doc = (
        "\n\n---\n\n".join(front_sections)
        + "\n\n---\n\n"
        + status_banner
        + "\n\n---\n\n"
        + "\n\n---\n\n".join(body_sections)
        + "\n"
    )

    MASTER_DIR.mkdir(parents=True, exist_ok=True)
    MASTER_FILE.write_text(final_doc, encoding="utf-8")
    TOC_FILE.write_text(status_banner, encoding="utf-8")

    # Re-run exact stats on final written document
    _, final_stats = extract_toc_and_validate(final_doc)
    print("Master document assembled successfully:")
    print(f"  Master file      : {MASTER_FILE}")
    print(f"  TOC file         : {TOC_FILE}")
    print(f"  Completed phases : {completed}/{total}")
    print(f"  Lines            : {final_stats['lines']:,}")
    print(f"  Words            : {final_stats['words']:,}")
    print(f"  Headings (H1/2/3): {final_stats['h1']} / {final_stats['h2']} / {final_stats['h3']}")
    print(f"  Code blocks      : {final_stats['code_blocks']}")
    print(f"  Mermaid diagrams : {final_stats['mermaid_diagrams']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(build())
