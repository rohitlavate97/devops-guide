#!/usr/bin/env python3
"""Offline static security & correctness linter for Nginx 1.30 configs in this project.

Complements (does not replace) live `sudo nginx -t` on the target Linux host.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path


def strip_comments(text: str) -> str:
    return "\n".join(
        line.split("#", 1)[0] if not line.lstrip().startswith("#") else ""
        for line in text.splitlines()
    )


def check_balanced_braces(text: str, label: str) -> list[str]:
    depth = 0
    for ch in text:
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth < 0:
                return [f"{label}: unexpected closing brace '}}'"]
    if depth != 0:
        return [f"{label}: unbalanced braces (final depth={depth})"]
    return []


def validate_project(project_root: Path) -> list[str]:
    errors: list[str] = []
    nginx_dir = project_root / "nginx"
    files = sorted(nginx_dir.rglob("*.conf"))
    if not files:
        return ["No .conf files found under nginx/"]

    combined = ""
    defined_upstreams: set[str] = set()
    used_upstreams: set[str] = set()

    for path in files:
        raw = path.read_text(encoding="utf-8")
        code = strip_comments(raw)
        rel = str(path.relative_to(project_root))
        errors.extend(check_balanced_braces(code, rel))

        # 1. Deprecated Nginx <1.25.1 listen ... http2 syntax
        if re.search(r"listen\s+[^;]*\bhttp2\b[^;]*;", code):
            errors.append(f"{rel}: deprecated 'listen ... http2;' found — use 'http2 on;'")

        # 2. Obsolete TLS protocols (exact token match avoids false hit on TLSv1.2/TLSv1.3)
        for m in re.finditer(r"ssl_protocols\s+([^;]+);", code):
            bad_protos = {"SSLv2", "SSLv3", "TLSv1", "TLSv1.0", "TLSv1.1"}
            for tok in m.group(1).split():
                if tok in bad_protos:
                    errors.append(f"{rel}: insecure TLS/SSL protocol enabled: {tok}")

        # 3. Collect upstream definitions & references
        for m in re.finditer(r"upstream\s+([A-Za-z0-9_]+)\s*\{", code):
            defined_upstreams.add(m.group(1))
        for m in re.finditer(r"proxy_pass\s+https?://([A-Za-z0-9_]+)", code):
            used_upstreams.add(m.group(1))

        combined += "\n" + code

    # 4. Cross-check upstream references
    missing = used_upstreams - defined_upstreams
    for name in sorted(missing):
        errors.append(f"proxy_pass references undefined upstream '{name}'")

    # 5. Required production controls
    required_snippets = [
        ("http2 on;", "HTTP/2 modern directive missing"),
        ("server_tokens off;", "server_tokens off missing"),
        ("proxy_set_header X-Forwarded-Proto $scheme;", "X-Forwarded-Proto overwrite missing"),
        ("proxy_set_header X-Forwarded-For $remote_addr;", "Anti-spoofing X-Forwarded-For overwrite missing"),
        ('proxy_set_header Forwarded "";', "RFC 7239 Forwarded header sanitization missing"),
        ("proxy_buffering off;", "SSE/AI streaming route must disable proxy_buffering"),
        ("location ^~ /actuator", "Public /actuator block missing"),
        ("keepalive ", "Upstream keepalive pooling missing"),
    ]
    for needle, msg in required_snippets:
        if needle not in combined:
            errors.append(f"Policy violation: {msg} (expected '{needle}')")

    # 6. Spring Boot 4.2 deprecated property conflict check
    for yml in sorted((project_root / "spring-boot").rglob("application.yml")):
        ytext = yml.read_text(encoding="utf-8")
        has_old = bool(re.search(r"^\s*forward-headers-strategy\s*:", ytext, re.M))
        has_new = "forwarded:" in ytext and "strategy:" in ytext
        if has_old and has_new:
            errors.append(f"{yml.relative_to(project_root)}: sets both deprecated and new forwarded-header properties!")
        if has_old:
            errors.append(f"{yml.relative_to(project_root)}: uses deprecated server.forward-headers-strategy (use Spring Boot 4.2 server.request.header.forwarded)")

    return errors


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    errs = validate_project(root)
    if errs:
        print("FAILED static validation:", file=sys.stderr)
        for e in errs:
            print(f"  - {e}", file=sys.stderr)
        return 1
    print("OK: All Nginx 1.30, TLS, anti-spoofing, upstream, and Spring Boot 4.2 checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
