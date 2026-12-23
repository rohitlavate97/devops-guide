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
from pathlib import Path

BOOK_ROOT = Path(__file__).resolve().parent.parent
REPO_ROOT = BOOK_ROOT.parent
STATE_FILE = BOOK_ROOT / "BOOK_STATE.json"
MASTER_FILE = BOOK_ROOT / "master" / "Modern_DevOps_Software_AI_Engineering_Master.md"
HTML_OUT = BOOK_ROOT / "master" / "book_render.html"

CSS = """
@page {
  size: A4;
  margin: 18mm 14mm 18mm 14mm;
  @top-left { content: "Modern DevOps Engineering: Software Developers & AI Engineers"; font-size: 7.5pt; color: #64748b; }
  @bottom-left { content: "Enterprise Engineering Reference"; font-size: 7.5pt; color: #64748b; }
  @bottom-right { content: "Page " counter(page) " of " counter(pages); font-size: 7.5pt; color: #334155; }
}
body { font-family: "Segoe UI", system-ui, -apple-system, sans-serif; font-size: 9.5pt; line-height: 1.48; color: #0f172a; max-width: 100%; }
h1 { font-size: 19pt; color: #0f172a; border-bottom: 2px solid #0284c7; padding-bottom: 4pt; page-break-before: always; margin-top: 12pt; }
h1:first-of-type { page-break-before: avoid; }
h2 { font-size: 14pt; color: #0369a1; border-bottom: 1px solid #cbd5e1; padding-bottom: 2pt; margin-top: 16pt; page-break-after: avoid; }
h3 { font-size: 11.2pt; color: #1e293b; margin-top: 12pt; page-break-after: avoid; }
pre { background: #0f172a; color: #e2e8f0; padding: 8pt 10pt; border-radius: 4pt; overflow-x: auto; font-size: 7.6pt; line-height: 1.38; page-break-inside: avoid; white-space: pre-wrap; word-break: break-word; }
code { font-family: "Cascadia Code", "Consolas", monospace; font-size: 8.3pt; background: #f1f5f9; padding: 1pt 3pt; border-radius: 2pt; }
pre code { background: transparent; color: inherit; padding: 0; }
table { border-collapse: collapse; width: 100%; margin: 8pt 0; font-size: 8.2pt; page-break-inside: avoid; }
th { background: #0f172a; color: #ffffff; text-align: left; padding: 5pt 6pt; border: 1px solid #334155; }
td { padding: 4pt 6pt; border: 1px solid #cbd5e1; vertical-align: top; }
tr:nth-child(even) td { background: #f8fafc; }
blockquote { border-left: 3px solid #0284c7; background: #f0f9ff; margin: 8pt 0; padding: 6pt 10pt; color: #0c4a6e; page-break-inside: avoid; }
.mermaid { background: #f8fafc; border: 1px solid #cbd5e1; padding: 8pt; border-radius: 4pt; margin: 8pt 0; page-break-inside: avoid; text-align: center; }
a { color: #0369a1; text-decoration: none; }
hr { border: none; border-top: 1px solid #e2e8f0; margin: 14pt 0; }
"""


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

    body_html = markdown.markdown(
        md_text,
        extensions=["tables", "fenced_code", "toc", "sane_lists", "admonition"],
    )

    mermaid_script = ""
    if args.allow_network_mermaid:
        mermaid_script = (
            '<script type="module">'
            'import mermaid from "https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs";'
            'mermaid.initialize({ startOnLoad: true, theme: "neutral" });'
            '</script>'
        )

    full_html = (
        "<!doctype html><html lang='en'><head><meta charset='utf-8'>"
        f"<title>{html.escape(state['title'])}</title>"
        f"<style>{CSS}</style>{mermaid_script}</head>"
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
        f"--print-to-pdf={out_pdf}",
        HTML_OUT.as_uri(),
    ]
    res = subprocess.run(cmd, check=False, capture_output=True, text=True)
    if res.returncode != 0:
        print(res.stderr, file=sys.stderr)
        return res.returncode

    print(f"Generated PDF: {out_pdf}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
