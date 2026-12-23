# NexusFlow Multi-Module Build & Automated Testing System — Phase 06 Project

Maven **3.9.16** multi-module reactor (`nexus-common`, `order-service`, `catalog-service`) featuring **Java 21/25 LTS**, **JUnit 6.1.3**, **JaCoCo 0.8.16** (80% line coverage gate), **Maven Enforcer** (`dependencyConvergence`), **Failsafe** IT separation, reproducible timestamps, **SonarQube 2026.5 LTA / 2026.6** config, `-Psecurity` OWASP profile, and a **Gradle 9.9.4** Kotlin DSL side-by-side comparison.

## Verify Locally
```bash
python scripts/validate_maven_project.py
python -m unittest discover -s tests -v
# When online with Maven Central access:
mvn -B -T 1C verify
mvn -B -Psecurity verify
```
