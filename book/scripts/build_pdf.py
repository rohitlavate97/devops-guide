#!/usr/bin/env python3
"""Compile the single consolidated master Markdown document into the final PDF
with exact clickable TOC page numbers, an alphabetical clickable Back-of-Book
Subject Index (Appendix C), and collapsible hierarchical PDF sidebar bookmarks.

By default, refuses to build the final filename unless BOOK_STATE.json marks all
20 phases complete (`final_pdf_ready: true`). Pass `--allow-draft` to generate
an internal draft preview PDF named `DRAFT_Preview.pdf`.

Requires: Python package `markdown` (plus optional `pygments` for syntax
highlighting and `pypdf` for exact page-number TOC/Index convergence, internal
`/GoTo` page jumps, and collapsible PDF sidebar bookmarks), plus local Google
Chrome or Microsoft Edge for HTML->PDF paged rendering.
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
GLOSSARY_FILE = BOOK_ROOT / "appendices" / "01_glossary.md"
HTML_OUT = BOOK_ROOT / "master" / "book_render.html"

PAGE_JUMP_PREFIX = "https://pdfjump.invalid/page/"

EXTRA_INDEX_TERMS = [
    ("Ansible", r"\bAnsible\b"),
    ("Argo CD", r"\bArgo\s+CD\b"),
    ("Argo Rollouts", r"\bArgo\s+Rollouts\b"),
    ("AWS", r"\bAWS\b"),
    ("Bash", r"\bBash\b"),
    ("BentoML", r"\bBentoML\b"),
    ("Checkov", r"\bCheckov\b"),
    ("CodeQL", r"\bCodeQL\b"),
    ("Docker", r"\bDocker\b"),
    ("Docker Compose", r"\bDocker\s+Compose\b"),
    ("EKS", r"\bEKS\b"),
    ("Evidently AI", r"\bEvidently(?:\s+AI)?\b"),
    ("FastAPI", r"\bFastAPI\b"),
    ("Git", r"\bGit\b"),
    ("GitHub Actions", r"\bGitHub\s+Actions\b"),
    ("Grafana", r"\bGrafana\b"),
    ("Helm 4", r"\bHelm(?:\s+4)?\b"),
    ("Jaeger", r"\bJaeger\b"),
    ("Java 25", r"\bJava\s+25\b"),
    ("Jenkins", r"\bJenkins\b"),
    ("Kafka", r"\bKafka\b"),
    ("Kibana / ELK", r"\b(?:ELK|Kibana|OpenSearch)\b"),
    ("Kubernetes", r"\bKubernetes\b"),
    ("LangGraph", r"\bLangGraph\b"),
    ("Linux", r"\bLinux\b"),
    ("LiteLLM", r"\bLiteLLM\b"),
    ("Loki", r"\bLoki\b"),
    ("Maven", r"\bMaven\b"),
    ("NexusFlow", r"\bNexusFlow\b"),
    ("Nginx", r"\bNginx\b"),
    ("Ollama", r"\bOllama\b"),
    ("OpenSSH", r"\bOpenSSH\b"),
    ("OWASP ZAP", r"\bOWASP\s+ZAP\b"),
    ("PostgreSQL 18", r"\bPostgreSQL(?:\s+18)?\b"),
    ("Prometheus", r"\bPrometheus\b"),
    ("PromQL", r"\bPromQL\b"),
    ("Python", r"\bPython\b"),
    ("PyTorch", r"\bPyTorch\b"),
    ("Redis / Valkey", r"\b(?:Redis|Valkey)\b"),
    ("SonarQube", r"\bSonarQube\b"),
    ("Spring AI", r"\bSpring\s+AI\b"),
    ("Spring Boot", r"\bSpring\s+Boot\b"),
    ("systemd", r"\bsystemd\b"),
    ("Terraform", r"\bTerraform\b"),
    ("TLS 1.3", r"\bTLS\s+1\.3\b"),
    ("Trivy", r"\bTrivy\b"),
    ("Ubuntu", r"\bUbuntu\b"),
]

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
a { color: #0369a1; text-decoration: none; }
hr { border: none; border-top: 1px solid #e2e8f0; margin: 10pt 0; }

/* Clickable Table of Contents with dot leaders & exact page numbers */
.toc-list { list-style: none; padding-left: 0; margin: 4pt 0 0 0; }
.toc-item { display: flex; align-items: baseline; gap: 3pt; margin: 0.8pt 0; break-inside: avoid; page-break-inside: avoid; }
.toc-item a.toc-title { flex: 0 1 auto; color: #0f172a; }
.toc-lvl-1 { font-weight: 700; font-size: 8.5pt; margin-top: 5pt; border-bottom: 0.5pt solid #cbd5e1; padding-bottom: 1pt; }
.toc-lvl-1 a.toc-title, .toc-lvl-1 a.toc-pg { color: #0f172a; }
.toc-lvl-2 { padding-left: 11pt; font-weight: 600; font-size: 7.9pt; }
.toc-lvl-2 a.toc-title { color: #0369a1; }
.toc-lvl-3 { padding-left: 22pt; font-size: 7.3pt; }
.toc-lvl-3 a.toc-title { color: #334155; }
.toc-dots { flex: 1 1 auto; border-bottom: 0.6pt dotted #94a3b8; margin: 0 3pt; min-width: 8pt; transform: translateY(-1.8pt); }
.toc-pg { flex: 0 0 auto; font-variant-numeric: tabular-nums; font-weight: 600; font-size: 7.6pt; color: #0369a1; padding-left: 2pt; }

/* Back-of-Book Alphabetical Index (Appendix C) */
.index-columns { column-count: 2; column-gap: 15pt; font-size: 7.1pt; line-height: 1.28; margin-top: 5pt; }
.index-group { break-inside: avoid-column; margin-bottom: 4.5pt; }
.index-letter { font-size: 9.2pt; font-weight: 700; color: #0369a1; border-bottom: 0.9pt solid #0284c7; margin: 4pt 0 2pt 0; padding-bottom: 0.5pt; break-after: avoid; }
.index-entry { margin: 1.1pt 0; break-inside: avoid; }
.index-term { font-weight: 600; color: #0f172a; }
.index-entry a { color: #0369a1; font-weight: 600; font-variant-numeric: tabular-nums; }
.index-note { font-size: 7.8pt; color: #475569; margin-bottom: 4pt; }
"""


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
            body_html = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", body_html)
            body_html = re.sub(r"`([^`]+)`", r"<code>\1</code>", body_html)
            out.append("")
            out.append(f'<blockquote class="callout-{kind.lower()}"><span class="callout-title">{kind}</span>{body_html}</blockquote>')
            out.append("")
            i = j
            continue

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


def parse_toc_entries(md_text: str) -> list[tuple[int, str, str]]:
    """Extract (level 1..3, plain title, slug) from the generated Table of Contents section."""
    m = re.search(r"(?ms)^# Table of Contents\s*\n(.*?)^---\s*$", md_text)
    if not m:
        return []
    entries: list[tuple[int, str, str]] = []
    for ln in m.group(1).splitlines():
        em = re.match(r"^(\s*)-\s+\[(.+?)\]\(#([^)]+)\)\s*$", ln)
        if not em:
            continue
        indent, title, slug = em.groups()
        level = min(3, max(1, len(indent) // 2 + 1))
        entries.append((level, title.replace("`", ""), slug))
    return entries


def build_toc_html(entries: list[tuple[int, str, str]], page_map: dict[str, int]) -> str:
    items = ['<ul class="toc-list">']
    for level, title, slug in entries:
        pg = page_map.get(slug)
        pg_html = f'<span class="toc-dots"></span><a class="toc-pg" href="#{html.escape(slug)}">{pg}</a>' if pg else ""
        items.append(
            f'<li class="toc-item toc-lvl-{level}">'
            f'<a class="toc-title" href="#{html.escape(slug)}">{html.escape(title)}</a>'
            f"{pg_html}</li>"
        )
    items.append("</ul>")
    return "\n".join(items)


def load_index_terms() -> list[tuple[str, re.Pattern[str]]]:
    """Collect curated core terms + Appendix A glossary terms (deduplicated)."""
    terms: dict[str, re.Pattern[str]] = {}
    for label, pattern in EXTRA_INDEX_TERMS:
        terms[label.lower()] = (label, re.compile(pattern, re.I))

    if GLOSSARY_FILE.exists():
        for line in GLOSSARY_FILE.read_text(encoding="utf-8").splitlines():
            if not line.startswith("| **"):
                continue
            parts = [p.strip() for p in line.split("|")]
            if len(parts) < 3:
                continue
            raw_term = re.sub(r"\*\*|`", "", parts[1]).strip()
            # Keep short readable display label and primary lookup keyword
            search_key = re.split(r"\s*[\(/]", raw_term, maxsplit=1)[0].strip()
            if len(search_key) < 3 or search_key.lower() in terms:
                continue
            # Match literal keyword cleanly with word boundaries when alphanumeric
            escaped = re.escape(search_key)
            pat = rf"(?<![A-Za-z0-9]){escaped}(?![A-Za-z0-9])"
            terms[search_key.lower()] = (raw_term, re.compile(pat, re.I))

    ordered = sorted(terms.values(), key=lambda kv: kv[0].lower().lstrip("-."))
    return ordered


def build_index_html(page_texts: list[str], toc_pages: set[int], max_pages_per_term: int = 10) -> str:
    """Scan extracted body pages and emit a 2-column alphabetical HTML index with page jumps."""
    terms = load_index_terms()
    grouped: dict[str, list[tuple[str, list[int]]]] = {}

    for label, pat in terms:
        hits: list[int] = []
        for idx, txt in enumerate(page_texts):
            pno = idx + 1
            if pno in toc_pages:
                continue
            if pat.search(txt):
                hits.append(pno)
        if not hits:
            continue
        # Cap extremely common terms to keep the index crisp while preserving first/last refs
        if len(hits) > max_pages_per_term:
            step = max(1, len(hits) // max_pages_per_term)
            sampled = hits[::step][: max_pages_per_term - 1]
            if hits[-1] not in sampled:
                sampled.append(hits[-1])
            hits = sampled

        first = label.lstrip("`.- ").upper()[:1]
        bucket = first if "A" <= first <= "Z" else "#"
        grouped.setdefault(bucket, []).append((label, hits))

    parts = [
        '<h1 id="appendix-c-subject-index">Appendix C — Subject Index</h1>',
        '<p class="index-note">Alphabetical index of core technologies, standards, commands, and glossary terms. '
        'Click any page number to jump directly to that page in the PDF (high-frequency terms show representative key pages across the book).</p>',
        '<div class="index-columns">',
    ]
    for letter in sorted(grouped.keys(), key=lambda c: ("~" if c == "#" else c)):
        parts.append('<div class="index-group">')
        parts.append(f'<div class="index-letter">{html.escape(letter)}</div>')
        for label, pages in grouped[letter]:
            links = ", ".join(f'<a href="{PAGE_JUMP_PREFIX}{p}">{p}</a>' for p in pages)
            parts.append(f'<div class="index-entry"><span class="index-term">{html.escape(label)}</span> — {links}</div>')
        parts.append("</div>")
    parts.append("</div>")
    return "\n".join(parts)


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


def render_html(
    state: dict,
    md_text: str,
    *,
    toc_entries: list[tuple[int, str, str]],
    page_map: dict[str, int] | None,
    index_html: str,
    mermaid_js: Path | None,
    allow_network_mermaid: bool,
) -> str:
    import markdown  # type: ignore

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

    working = md_text
    # Preserve mermaid fenced blocks before alert/list normalization
    mermaid_pattern = re.compile(r"```mermaid\r?\n(.*?)\r?\n```", re.DOTALL)
    working = mermaid_pattern.sub(
        lambda m: f'\n<div class="mermaid">\n{html.escape(m.group(1))}\n</div>\n',
        working,
    )
    working = normalize_markdown_lists_and_alerts(working)

    toc_placeholder = "<!--__REPLACED_TOC_LIST__-->"
    if page_map is not None and toc_entries:
        # Swap the Markdown bullet TOC list for our structured dot-leader TOC placeholder
        working = re.sub(
            r"(?ms)(^# Table of Contents\s*\n.*?>\s*\*\*Final Consolidated PDF Target:\*\*[^\n]*\n)\s*-\s+\[.*?\]\(#[^)]+\).*?(?=^---\s*$)",
            lambda m: m.group(1) + "\n" + toc_placeholder + "\n\n",
            working,
            count=1,
        )

    body_html = markdown.markdown(
        working,
        extensions=extensions,
        extension_configs=extension_configs,
    )
    if page_map is not None and toc_entries:
        body_html = body_html.replace(toc_placeholder, build_toc_html(toc_entries, page_map))
    if index_html:
        body_html = body_html + "\n<hr />\n" + index_html

    mermaid_script = ""
    if mermaid_js and mermaid_js.exists():
        mermaid_script = (
            f'<script src="{mermaid_js.resolve().as_uri()}"></script>'
            '<script>mermaid.initialize({ startOnLoad: true, theme: "neutral", securityLevel: "strict", flowchart: { htmlLabels: false } });</script>'
        )
    elif allow_network_mermaid:
        mermaid_script = (
            '<script type="module">'
            'import mermaid from "https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs";'
            'mermaid.initialize({ startOnLoad: true, theme: "neutral", securityLevel: "strict", flowchart: { htmlLabels: false } });'
            "</script>"
        )

    return (
        "<!doctype html><html lang='en'><head><meta charset='utf-8'>"
        f"<title>{html.escape(state['title'])}</title>"
        f"<style>{CSS}\n{pygments_css}</style>{mermaid_script}</head>"
        f"<body>{body_html}</body></html>"
    )


def print_pdf(browser: Path, html_path: Path, pdf_path: Path, virtual_time_budget: int) -> None:
    cmd = [
        str(browser),
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--virtual-time-budget={virtual_time_budget}",
        f"--print-to-pdf={pdf_path}",
        html_path.as_uri(),
    ]
    res = subprocess.run(cmd, check=False, capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(res.stderr or f"Chrome exited {res.returncode}")


def extract_page_map(pdf_path: Path) -> tuple[dict[str, int], list[str]]:
    from pypdf import PdfReader  # type: ignore

    reader = PdfReader(str(pdf_path))
    page_map: dict[str, int] = {}
    for name, dest in reader.named_destinations.items():
        slug = name.lstrip("/")
        pidx = reader.get_destination_page_number(dest)
        if pidx is not None:
            page_map[slug] = pidx + 1
    texts = [(pg.extract_text() or "") for pg in reader.pages]
    return page_map, texts


def postprocess_pdf_links_and_outlines(
    raw_pdf: Path,
    final_pdf: Path,
    toc_entries: list[tuple[int, str, str]],
    page_map: dict[str, int],
) -> tuple[int, int]:
    """Convert placeholder page-jump URI links to native internal `/GoTo` actions
    and attach collapsible hierarchical H1->H2->H3 PDF sidebar bookmarks."""
    from pypdf import PdfReader, PdfWriter  # type: ignore
    from pypdf.generic import ArrayObject, DictionaryObject, NameObject, NumberObject  # type: ignore

    reader = PdfReader(str(raw_pdf))
    writer = PdfWriter()
    writer.clone_document_from_reader(reader)

    converted_jumps = 0
    for page in writer.pages:
        annots = page.get("/Annots")
        if not annots:
            continue
        for ref in annots:
            annot = ref.get_object()
            action = annot.get("/A")
            if not action:
                continue
            action_obj = action.get_object()
            uri = str(action_obj.get("/URI", ""))
            if not uri.startswith(PAGE_JUMP_PREFIX):
                continue
            target_pno = int(uri[len(PAGE_JUMP_PREFIX) :]) - 1
            if 0 <= target_pno < len(writer.pages):
                dest = ArrayObject([writer.pages[target_pno].indirect_reference, NameObject("/Fit")])
                annot[NameObject("/Dest")] = dest
                del annot[NameObject("/A")]
                converted_jumps += 1

    # Add collapsible sidebar outline tree (H1 -> H2 -> H3)
    outline_count = 0
    last_h1 = None
    last_h2 = None
    for level, title, slug in toc_entries:
        pno = page_map.get(slug)
        if pno is None or not (1 <= pno <= len(writer.pages)):
            continue
        if level == 1:
            last_h1 = writer.add_outline_item(title=title, page_number=pno - 1, is_open=False)
            last_h2 = None
            outline_count += 1
        elif level == 2:
            last_h2 = writer.add_outline_item(title=title, page_number=pno - 1, parent=last_h1, is_open=False)
            outline_count += 1
        else:
            writer.add_outline_item(title=title, page_number=pno - 1, parent=last_h2 or last_h1)
            outline_count += 1

    # Include Appendix C — Subject Index as its own top-level bookmark
    idx_pno = None
    if "appendix-c-subject-index" in page_map:
        idx_pno = page_map["appendix-c-subject-index"] - 1
    else:
        for i, pg in enumerate(reader.pages):
            if "Appendix C — Subject Index" in (pg.extract_text() or ""):
                idx_pno = i
                break
    if idx_pno is not None and 0 <= idx_pno < len(writer.pages):
        writer.add_outline_item(title="Appendix C — Subject Index", page_number=idx_pno, is_open=False)
        outline_count += 1

    # Hint PDF viewers to open with the Bookmarks sidebar visible
    writer._root_object[NameObject("/PageMode")] = NameObject("/UseOutlines")

    with final_pdf.open("wb") as fh:
        writer.write(fh)
    return converted_jumps, outline_count


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--allow-draft", action="store_true", help="Build a draft preview before Phase 20.")
    parser.add_argument("--allow-network-mermaid", action="store_true", help="Load mermaid.js from CDN during headless print.")
    parser.add_argument("--mermaid-js", type=Path, default=None, help="Path to local mermaid.min.js for offline SVG rendering.")
    parser.add_argument("--virtual-time-budget", type=int, default=90000, help="ms budget for headless Chrome Mermaid rendering.")
    parser.add_argument("--no-index", action="store_true", help="Skip 2-pass page-number TOC, Index, and bookmarks.")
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
        import markdown  # noqa: F401
    except ImportError:
        print("ERROR: Install the 'markdown' package (`pip install markdown pygments pypdf`) to render HTML.", file=sys.stderr)
        return 1

    has_pypdf = False
    if not args.no_index:
        try:
            import pypdf  # noqa: F401

            has_pypdf = True
        except ImportError:
            print("WARN: 'pypdf' not installed; skipping exact TOC page numbers, Subject Index, and bookmarks.", file=sys.stderr)

    if not MASTER_FILE.exists():
        print(f"ERROR: Master markdown missing: {MASTER_FILE}. Run build_master.py first.", file=sys.stderr)
        return 1

    browser = find_browser()
    if not browser:
        print("ERROR: No Chrome/Edge binary found for PDF printing.", file=sys.stderr)
        return 1

    md_text = MASTER_FILE.read_text(encoding="utf-8")
    toc_entries = parse_toc_entries(md_text)
    out_pdf = (
        REPO_ROOT / state["final_pdf_filename"]
        if state.get("final_pdf_ready")
        else BOOK_ROOT / "master" / "DRAFT_Preview.pdf"
    )
    tmp_pdf = BOOK_ROOT / "master" / "_build_pass.pdf"

    if not has_pypdf:
        HTML_OUT.write_text(
            render_html(state, md_text, toc_entries=toc_entries, page_map=None, index_html="", mermaid_js=args.mermaid_js, allow_network_mermaid=args.allow_network_mermaid),
            encoding="utf-8",
        )
        print_pdf(browser, HTML_OUT, out_pdf, args.virtual_time_budget)
        print(f"Generated PDF: {out_pdf} ({out_pdf.stat().st_size:,} bytes)")
        return 0

    # Pass 1: initial layout without TOC page numbers or Appendix C
    HTML_OUT.write_text(
        render_html(state, md_text, toc_entries=toc_entries, page_map=None, index_html="", mermaid_js=args.mermaid_js, allow_network_mermaid=args.allow_network_mermaid),
        encoding="utf-8",
    )
    print_pdf(browser, HTML_OUT, tmp_pdf, args.virtual_time_budget)
    prev_map, prev_texts = extract_page_map(tmp_pdf)

    # Converge exact page numbers (handles any slight TOC height shift automatically!)
    final_map = prev_map
    final_texts = prev_texts
    for pass_num in (2, 3, 4):
        toc_start = final_map.get("table-of-contents", 1)
        first_body = final_map.get("phase-01-linux-administration-and-operating-system-fundamentals", toc_start)
        toc_pages = set(range(toc_start, first_body))
        idx_start = final_map.get("appendix-c-subject-index")
        if idx_start is None:
            for i, txt in enumerate(final_texts):
                if "Appendix C — Subject Index" in txt:
                    idx_start = i + 1
                    break
        index_self_pages = set(range(idx_start, len(final_texts) + 1)) if idx_start else set()
        index_html = build_index_html(final_texts, toc_pages | index_self_pages)

        HTML_OUT.write_text(
            render_html(state, md_text, toc_entries=toc_entries, page_map=final_map, index_html=index_html, mermaid_js=args.mermaid_js, allow_network_mermaid=args.allow_network_mermaid),
            encoding="utf-8",
        )
        print_pdf(browser, HTML_OUT, tmp_pdf, args.virtual_time_budget)
        cur_map, cur_texts = extract_page_map(tmp_pdf)

        diffs = sum(1 for _, _, slug in toc_entries if cur_map.get(slug) != final_map.get(slug))
        print(f"Pass {pass_num}: pages={len(cur_texts)} toc_page_shifts={diffs}")
        final_map, final_texts = cur_map, cur_texts
        if diffs == 0:
            break

    converted, outlines = postprocess_pdf_links_and_outlines(tmp_pdf, out_pdf, toc_entries, final_map)
    tmp_pdf.unlink(missing_ok=True)
    print(
        f"Generated indexed PDF: {out_pdf} "
        f"({out_pdf.stat().st_size:,} bytes, {len(final_texts)} pages, "
        f"{outlines} sidebar bookmarks, {converted} index page-jump links)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
