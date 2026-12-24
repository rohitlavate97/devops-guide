#!/usr/bin/env python3
"""Offline security & policy validator for Phase 08 Jenkins enterprise project."""

from __future__ import annotations

import re
import sys
from pathlib import Path


def validate(root: Path) -> list[str]:
    errors: list[str] = []

    casc = (root / "casc/jenkins.yaml").read_text(encoding="utf-8")
    if "numExecutors: 0" not in casc:
        errors.append("casc/jenkins.yaml: controller MUST set numExecutors: 0!")
    if "roleBased:" not in casc:
        errors.append("casc/jenkins.yaml: missing RBAC authorizationStrategy")

    groovy = (root / "vars/nexusSpringPipeline.groovy").read_text(encoding="utf-8")
    # Brace balance check
    if groovy.count("{") != groovy.count("}"):
        errors.append("vars/nexusSpringPipeline.groovy: unbalanced braces")
    # Detect secret interpolation anti-pattern in double-quoted sh "..."
    if re.search(r'sh\s+"[^"]*\$\{(SONAR_TOKEN|REG_PASS|TOKEN|SECRET|PASSWORD)', groovy):
        errors.append("SECURITY: Groovy double-quoted sh interpolates secret variable!")
    for required in ("disableConcurrentBuilds()", "timeout(", "cleanWs()", "withCredentials("):
        if required not in groovy:
            errors.append(f"vars/nexusSpringPipeline.groovy: missing {required}")

    jf = (root / "Jenkinsfile").read_text(encoding="utf-8")
    if "@v1.0.0" not in jf:
        errors.append("Jenkinsfile: Shared Library must be pinned to a release tag, not @main")

    pod = (root / "k8s/agent-pod.yaml").read_text(encoding="utf-8")
    if "runAsNonRoot: true" not in pod:
        errors.append("k8s/agent-pod.yaml: agent pod must enforce runAsNonRoot: true")
    if "docker.sock" in pod:
        errors.append("k8s/agent-pod.yaml: avoid mounting host docker.sock")

    return errors


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    errs = validate(root)
    if errs:
        print("FAILED Jenkins validation:", file=sys.stderr)
        for e in errs:
            print(f"  - {e}", file=sys.stderr)
        return 1
    print("OK: Jenkins 2.580.3 JCasC, RBAC, Shared Library, secret safety, and K8s agent checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
