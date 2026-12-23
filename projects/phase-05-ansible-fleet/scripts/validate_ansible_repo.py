#!/usr/bin/env python3
"""Offline static validator for the Phase 05 Ansible repository (zero external deps)."""

from __future__ import annotations

import re
import sys
from pathlib import Path


def validate_repo(root: Path) -> list[str]:
    errors: list[str] = []

    # 1. Security checks in ansible.cfg
    cfg = (root / "ansible.cfg").read_text(encoding="utf-8")
    if "host_key_checking = True" not in cfg:
        errors.append("ansible.cfg: host_key_checking must be True")
    if "ForwardAgent=no" not in cfg:
        errors.append("ansible.cfg: ssh_args should enforce ForwardAgent=no")

    # 2. Check all role & playbook task files use FQCNs and guard command/shell with changed_when
    yaml_files = sorted(list((root / "playbooks").rglob("*.yml")) + list((root / "roles").rglob("tasks/*.yml")) + list((root / "molecule").rglob("*.yml")))
    short_mod_re = re.compile(r"^\s+(apt|yum|dnf|copy|template|file|user|group|service|systemd|shell|command|lineinfile):\s*$", re.M)
    for f in yaml_files:
        text = f.read_text(encoding="utf-8")
        rel = str(f.relative_to(root))
        for m in short_mod_re.finditer(text):
            errors.append(f"{rel}: non-FQCN module '{m.group(1)}' used — use ansible.builtin.*")
        if "ansible.builtin.command:" in text and "changed_when:" not in text:
            errors.append(f"{rel}: ansible.builtin.command missing explicit changed_when:")
        if "ignore_errors: true" in text.lower():
            errors.append(f"{rel}: avoid ignore_errors: true (use failed_when/register)")
        if "listen 443 ssl http2" in text:
            errors.append(f"{rel}: deprecated Nginx listen ... http2 syntax found")

    # 3. Check Jinja2 template block balance ({% for %}/{% endfor %}, {% if %}/{% endif %})
    for tpl in sorted((root / "roles").rglob("*.j2")):
        t = tpl.read_text(encoding="utf-8")
        rel = str(tpl.relative_to(root))
        if "{{ ansible_managed }}" not in t:
            errors.append(f"{rel}: missing '{{{{ ansible_managed }}}}' header")
        fors = len(re.findall(r"\{%-?\s*for\b", t))
        endfors = len(re.findall(r"\{%-?\s*endfor\b", t))
        if fors != endfors:
            errors.append(f"{rel}: unbalanced Jinja2 for/endfor ({fors} vs {endfors})")
        ifs = len(re.findall(r"\{%-?\s*if\b", t))
        endifs = len(re.findall(r"\{%-?\s*endif\b", t))
        if ifs != endifs:
            errors.append(f"{rel}: unbalanced Jinja2 if/endif ({ifs} vs {endifs})")

    # 4. Ensure dynamic inventory uses amazon.aws.aws_ec2 FQCN
    dyn = (root / "inventories/prod/aws_ec2.yml").read_text(encoding="utf-8")
    if "plugin: amazon.aws.aws_ec2" not in dyn:
        errors.append("inventories/prod/aws_ec2.yml: missing FQCN plugin amazon.aws.aws_ec2")

    return errors


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    errs = validate_repo(root)
    if errs:
        print("FAILED Ansible validation:", file=sys.stderr)
        for e in errs:
            print(f"  - {e}", file=sys.stderr)
        return 1
    print("OK: All Ansible FQCN, security, changed_when, dynamic inventory, and Jinja2 checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
