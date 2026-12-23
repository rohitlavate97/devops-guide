# Phase 06 (Part 3) — Industry Application, Trade-Offs, and Best Practices

## 6.6 Industry-Level Application (Section D)
- **Startups:** Maven Wrapper or Gradle Wrapper + JUnit 6 + Dependabot + GitHub Packages (zero self-hosted Nexus overhead).
- **SaaS:** Multi-module builds, **Testcontainers** against real PostgreSQL/Kafka, SonarQube Cloud/LTA quality gates on *New Code*.
- **FinTech:** Mandatory reproducible builds, **AWS CodeArtifact / Artifactory** internal proxies (air-gapped/vetted upstream mirrors), strict CVE gates (`CVSS >= 7` fails CI!), signed artifacts & SBOMs (Phase 15).
- **AI / Python Crossover:** Mirror the exact same discipline for **FastAPI/ML** repos (`uv.lock`, `ruff`, `pytest --cov`, `pip-audit`/Trivy `fs`, immutable wheel/container registries!).

## 6.7 Trade-Off Analyses (Section E)

### Maven 3.9/3.10 vs. Gradle 9.9
| Dimension | **Apache Maven (`3.9.16` / `3.10.3`)** | **Gradle (`9.9.4`)** |
| :--- | :--- | :--- |
| **Learning curve & predictability** | **Best** (strict XML conventions) | Medium–High (DSL flexibility can sprawl) |
| **Incremental build speed / cache** | Moderate (plugin-dependent; `mvnd` helps) | **Best** (build cache + configuration cache!) |
| **Enterprise Java ubiquity** | **Dominant** in Spring Boot enterprises | Dominant in Android, Kotlin, huge polyglot monorepos |
| **Maintenance risk** | **Very low** | Higher across major Gradle upgrades |

**Verdict:** Default to **Maven** (`mvnw`) for standard Spring Boot microservices (clarity & convention); choose **Gradle 9** for huge multi-module repos needing remote build caching, Android, or Kotlin-heavy stacks.

## 6.8 Production Best Practices Checklist (Section G)
- [ ] Commit `mvnw` / `gradlew` wrapper scripts; pin every plugin version explicitly.
- [ ] Separate fast unit tests (`*Test`, Surefire) from integration tests (`*IT`, Failsafe + Testcontainers).
- [ ] Enforce **JaCoCo branch/line coverage** + **SonarQube *Clean as You Code*** on new code rather than blocking legacy files abruptly.
- [ ] Run **Maven Enforcer** (`requireJavaVersion`, `requireMavenVersion`, `dependencyConvergence`).
- [ ] Set `<project.build.outputTimestamp>` for bit-reproducible JARs; **never ship `-SNAPSHOT` to prod**.
- [ ] Scan transitive dependencies in CI (`Trivy fs` / Dependabot / OWASP Dependency-Check).
