#!/usr/bin/env python3
"""Compile the single consolidated master Markdown document into the final PDF.

By default, refuses to build the final filename unless BOOK_STATE.json marks all
20 phases complete (`final_pdf_ready: true`). Pass `--allow-draft` to generate
an internal draft preview PDF named `DRAFT_Preview.pdf`.

Requires: Python packages `markdown` and `pygments` (optional for highlighting),
plus local Google Chrome or Microsoft Edge for HTML->PDF paged rendering.
Mermaid diagrams are converted client-side if mermaid.js is available locally
(or via CDN when `--allow-network-mermaid` is explicitly passed).
"""

from __future__ import annotations

import argparse
import html
import json
import re
import shutil
import subprocess
import sys
from collections import Counter
from pathlib import Path

BOOK_ROOT = Path(__file__).resolve().parent.parent
REPO_ROOT = BOOK_ROOT.parent
STATE_FILE = BOOK_ROOT / "BOOK_STATE.json"
MASTER_FILE = BOOK_ROOT / "master" / "Modern_DevOps_Software_AI_Engineering_Master.md"
HTML_OUT = BOOK_ROOT / "master" / "book_render.html"

CSS = """
@page {
  size: A4;
  margin: 18mm 13mm 17mm 13mm;
  @top-left { content: "Modern DevOps Engineering: Software Developers & AI Engineers"; font-size: 7.2pt; color: #64748b; }
  @top-right { content: "Edition 1.1 — 20 Phases"; font-size: 7.2pt; color: #64748b; }
  @bottom-left { content: "NexusFlow Enterprise Engineering Reference"; font-size: 7.2pt; color: #64748b; }
  @bottom-right { content: "Page " counter(page) " of " counter(pages); font-size: 7.2pt; color: #334155; font-weight: 600; }
}
@page :first {
  margin: 11mm 13mm 11mm 13mm;
  @top-left { content: none; }
  @top-right { content: none; }
}
* { box-sizing: border-box; }
body { font-family: "Segoe UI", system-ui, -apple-system, sans-serif; font-size: 8.6pt; line-height: 1.42; color: #0f172a; max-width: 100%; margin: 0; }
h1 { font-size: 16.5pt; color: #0f172a; border-bottom: 2.5px solid #0284c7; padding-bottom: 2.5pt; page-break-before: always; margin: 3pt 0 7pt 0; break-after: avoid; }
h1:first-of-type { page-break-before: avoid; font-size: 19pt; color: #0f172a; border-bottom: 3.5px solid #0284c7; padding: 2pt 0 5pt 0; margin-top: 0; }
h2 { font-size: 11.8pt; color: #0369a1; border-bottom: 1px solid #cbd5e1; padding-bottom: 1.5pt; margin: 9.5pt 0 4pt 0; break-after: avoid; }
h3 { font-size: 9.8pt; color: #1e293b; margin: 7.5pt 0 3pt 0; break-after: avoid; }
p { margin: 3pt 0; }
ul, ol { margin: 3pt 0 4.5pt 15pt; padding: 0; }
li { margin: 1pt 0; }
pre { background: #0f172a; color: #e2e8f0; padding: 7pt 9pt; border-radius: 4pt; overflow-x: hidden; font-size: 7.2pt; line-height: 1.36; white-space: pre-wrap; word-break: break-word; margin: 6pt 0; }
code { font-family: "Cascadia Code", "Consolas", monospace; font-size: 8pt; background: #f1f5f9; color: #0f172a; padding: 0.8pt 2.5pt; border-radius: 2pt; }
pre code { background: transparent; color: inherit; padding: 0; font-size: inherit; }
.codehilite { background: #0f172a; border-radius: 4pt; margin: 6pt 0; }
.codehilite pre { margin: 0; background: transparent; }
table { border-collapse: collapse; width: 100%; margin: 7pt 0; font-size: 7.8pt; page-break-inside: auto; }
thead { display: table-header-group; }
tr { page-break-inside: avoid; break-inside: avoid; }
th { background: #0f172a; color: #ffffff; text-align: left; padding: 4pt 5.5pt; border: 1px solid #334155; font-weight: 600; }
td { padding: 3.2pt 5pt; border: 1px solid #cbd5e1; vertical-align: top; overflow-wrap: break-word; word-break: normal; }
tr:nth-child(even) td { background: #f8fafc; }
blockquote { border-left: 3.5px solid #0284c7; background: #f0f9ff; margin: 6pt 0; padding: 5pt 9pt; color: #0c4a6e; break-inside: avoid; border-radius: 0 3pt 3pt 0; }
blockquote.callout-warning { border-left-color: #d97706; background: #fffbeb; color: #78350f; }
blockquote.callout-caution { border-left-color: #dc2626; background: #fef2f2; color: #7f1d1d; }
blockquote.callout-tip { border-left-color: #059669; background: #ecfdf5; color: #064e3b; }
blockquote.callout-important { border-left-color: #7c3aed; background: #f5f3ff; color: #4c1d95; }
.callout-title { font-weight: 700; display: block; margin-bottom: 2pt; font-size: 7.8pt; letter-spacing: 0.04em; text-transform: uppercase; }
.mermaid { background: #f8fafc; border: 1px solid #cbd5e1; padding: 8pt; border-radius: 4pt; margin: 8pt 0; break-inside: avoid; text-align: center; }
.mermaid svg { max-width: 100%; max-height: 205mm; width: auto !important; height: auto !important; }
.mermaid-fallback { text-align: left; font-family: "Cascadia Code", "Consolas", monospace; font-size: 7pt; white-space: pre-wrap; color: #334155; }
a { color: #0369a1; text-decoration: none; }
hr { border: none; border-top: 1px solid #e2e8f0; margin: 10pt 0; }
"""

def normalize_markdown_lists_and_alerts(md_text: str) -> str:
    """Ensure blank lines before lists and convert GitHub alerts outside code fences."""
    out: list[str] = []
    lines = md_text.splitlines()
    in_fence = False
    fence_char = ""
    fence_len = 0
    i = 0
    while i < len(lines):
        line = lines[i]
        fm = re.match(r"^(`{3,}|~{3,})(.*)$", line)
        if fm:
            marker, info = fm.groups()
            if not in_fence:
                in_fence = True
                fence_char, fence_len = marker[0], len(marker)
            elif marker[0] == fence_char and len(marker) >= fence_len and not info.strip():
                in_fence = False
            out.append(line)
            i += 1
            continue

        if in_fence:
            out.append(line)
            i += 1
            continue

        am = re.match(r"^>\s*\[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]\s*$", line)
        if am:
            kind = am.group(1)
            j = i + 1
            body_parts: list[str] = []
            while j < len(lines) and lines[j].startswith(">"):
                piece = re.sub(r"^>\s?", "", lines[j]).strip()
                if piece:
                    body_parts.append(piece)
                j += 1
            body_html = html.escape(" ".join(body_parts))
            # Convert simple **bold** and `code` inside alert boxes
            body_html = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", body_html)
            body_html = re.sub(r"`([^`]+)`", r"<code>\1</code>", body_html)
            out.append("")
            out.append(f'<blockquote class="callout-{kind.lower()}"><span class="callout-title">{kind}</span>{body_html}</blockquote>')
            out.append("")
            i = j
            continue

        # Ensure blank line before list item following a non-empty paragraph line ending in ':' (incl. **Bold:**)
        if (
            out
            and out[-1].strip()
            and not out[-1].lstrip().startswith(("- ", "* ", ">", "#", "|", "<!--", "<"))
            and not re.match(r"^\d+\.\s", out[-1].lstrip())
            and (out[-1].rstrip().endswith(":") or out[-1].rstrip().endswith(":**"))
            and re.match(r"^(\s*[-*]\s+|\s*\d+\.\s+)", line)
        ):
            out.append("")

        out.append(line)
        i += 1

    return "\n".join(out)


def github_slug_factory():
    seen: Counter[str] = Counter()

    def slugify(value: str, separator: str = "-") -> str:
        cleaned = re.sub(r"`([^`]+)`", r"\1", value)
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

    return slugify


def find_browser() -> Path | None:
    candidates = [
        Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
        Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
        Path(r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"),
    ]
    for path in candidates:
        if path.exists():
            return path
    for name in ("google-chrome", "chromium", "msedge"):
        found = shutil.which(name)
        if found:
            return Path(found)
    return None


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--allow-draft", action="store_true", help="Build a draft preview before Phase 20.")
    parser.add_argument("--allow-network-mermaid", action="store_true", help="Load mermaid.js from CDN during headless print.")
    parser.add_argument("--mermaid-js", type=Path, default=None, help="Path to local mermaid.min.js for offline SVG rendering.")
    parser.add_argument("--virtual-time-budget", type=int, default=45000, help="ms budget for headless Chrome Mermaid rendering.")
    args = parser.parse_args()

    state = json.loads(STATE_FILE.read_text(encoding="utf-8"))
    if not state.get("final_pdf_ready") and not args.allow_draft:
        print(
            "BLOCKED: final_pdf_ready is false in BOOK_STATE.json. "
            "Complete all 20 phases first, or pass --allow-draft for an internal preview.",
            file=sys.stderr,
        )
        return 2

    try:
        import markdown  # type: ignore
    except ImportError:
        print("ERROR: Install the 'markdown' package (`pip install markdown pygments`) to render HTML.", file=sys.stderr)
        return 1

    pygments_css = ""
    extensions = ["tables", "fenced_code", "toc", "sane_lists"]
    extension_configs: dict[str, dict] = {"toc": {"slugify": github_slug_factory()}}
    try:
        from pygments.formatters import HtmlFormatter  # type: ignore

        pygments_css = HtmlFormatter(style="monokai").get_style_defs(".codehilite")
        extensions.append("codehilite")
        extension_configs["codehilite"] = {"guess_lang": False, "css_class": "codehilite"}
    except ImportError:
        pass

    if not MASTER_FILE.exists():
        print(f"ERROR: Master markdown missing: {MASTER_FILE}. Run build_master.py first.", file=sys.stderr)
        return 1

    md_text = MASTER_FILE.read_text(encoding="utf-8")
    # Preserve mermaid fenced blocks as <div class="mermaid">...</div>
    mermaid_pattern = re.compile(r"```mermaid\r?\n(.*?)\r?\n```", re.DOTALL)
    md_text = mermaid_pattern.sub(
        lambda m: f'\n<div class="mermaid">\n{html.escape(m.group(1))}\n</div>\n',
        md_text,
    )
    md_text = normalize_markdown_lists_and_alerts(md_text)

    body_html = markdown.markdown(
        md_text,
        extensions=extensions,
        extension_configs=extension_configs,
    )

    mermaid_script = ""
    if args.mermaid_js and args.mermaid_js.exists():
        mermaid_script = (
            f'<script src="{args.mermaid_js.resolve().as_uri()}"></script>'
            '<script>mermaid.initialize({ startOnLoad: true, theme: "neutral", securityLevel: "strict", flowchart: { htmlLabels: false } });</script>'
        )
    elif args.allow_network_mermaid:
        mermaid_script = (
            '<script type="module">'
            'import mermaid from "https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs";'
            'mermaid.initialize({ startOnLoad: true, theme: "neutral", securityLevel: "strict", flowchart: { htmlLabels: false } });'
            "</script>"
        )

    full_html = (
        "<!doctype html><html lang='en'><head><meta charset='utf-8'>"
        f"<title>{html.escape(state['title'])}</title>"
        f"<style>{CSS}\n{pygments_css}</style>{mermaid_script}</head>"
        f"<body>{body_html}</body></html>"
    )
    HTML_OUT.write_text(full_html, encoding="utf-8")

    browser = find_browser()
    if not browser:
        print(f"HTML written to {HTML_OUT}. No Chrome/Edge binary found for PDF printing.", file=sys.stderr)
        return 1

    out_pdf = (
        REPO_ROOT / state["final_pdf_filename"]
        if state.get("final_pdf_ready")
        else BOOK_ROOT / "master" / "DRAFT_Preview.pdf"
    )
    cmd = [
        str(browser),
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--virtual-time-budget={args.virtual_time_budget}",
        f"--print-to-pdf={out_pdf}",
        HTML_OUT.as_uri(),
    ]
    res = subprocess.run(cmd, check=False, capture_output=True, text=True)
    if res.returncode != 0:
        print(res.stderr, file=sys.stderr)
        return res.returncode

    print(f"Generated PDF: {out_pdf} ({out_pdf.stat().st_size:,} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
