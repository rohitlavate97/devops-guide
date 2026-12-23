#!/usr/bin/env python3
"""Offline XML & policy validator for the Phase 06 Maven multi-module project."""

from __future__ import annotations

import sys
import xml.etree.ElementTree as ET
from pathlib import Path

NS = {"m": "http://maven.apache.org/POM/4.0.0"}


def validate(root: Path) -> list[str]:
    errors: list[str] = []
    parent_pom = root / "pom.xml"
    tree = ET.parse(parent_pom)
    pe = tree.getroot()

    # Validate module directories & pom.xml files
    modules = [el.text.strip() for el in pe.findall(".//m:modules/m:module", NS) if el.text]
    if not modules:
        errors.append("Parent pom.xml defines no <modules>")
    for mod in modules:
        mod_pom = root / mod / "pom.xml"
        if not mod_pom.is_file():
            errors.append(f"Missing module POM: {mod}/pom.xml")
        else:
            ET.parse(mod_pom)  # Assert well-formed XML

    # Check reproducibility, Enforcer, JaCoCo, and JUnit 6 baseline
    props = {el.tag.split("}")[-1]: (el.text or "").strip() for el in pe.findall("./m:properties/*", NS)}
    if "project.build.outputTimestamp" not in props:
        errors.append("Missing reproducible build property project.build.outputTimestamp")
    if props.get("junit.version") != "6.1.3":
        errors.append(f"Expected junit.version=6.1.3, got {props.get('junit.version')}")
    if props.get("jacoco.version") != "0.8.16":
        errors.append(f"Expected jacoco.version=0.8.16, got {props.get('jacoco.version')}")

    raw = parent_pom.read_text(encoding="utf-8")
    for token in ("dependencyConvergence", "maven-enforcer-plugin", "jacoco-maven-plugin", "maven-failsafe-plugin", "failBuildOnCVSS"):
        if token not in raw:
            errors.append(f"Missing required build gate in pom.xml: {token}")

    sonar = (root / "sonar-project.properties").read_text(encoding="utf-8")
    if "sonar.token=" in sonar:
        errors.append("SECURITY: never commit sonar.token inside sonar-project.properties!")
    if "sonar.qualitygate.wait=true" not in sonar:
        errors.append("sonar-project.properties should set sonar.qualitygate.wait=true")

    return errors


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    errs = validate(root)
    if errs:
        print("FAILED Maven policy checks:", file=sys.stderr)
        for e in errs:
            print(f"  - {e}", file=sys.stderr)
        return 1
    print("OK: Maven 3.9 reactor, XML, reproducibility, JUnit 6.1.3, JaCoCo 0.8.16, Enforcer, and SonarQube checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
