# Phase 06 (Part 2) — Testing Pyramid, Coverage, SonarQube, Security Scanning, and Artifacts

## 6.3 JUnit 6, TestNG, Integration Testing, and API Testing (Topics 11–14)

```mermaid
flowchart TB
    E2E["E2E / Contract Tests (Few, Slow, Real Stack)"]
    INT["Integration Tests: @WebMvcTest / @SpringBootTest / Testcontainers (Medium)"]
    UNIT["Unit Tests: JUnit 6.1.3 / Mockito (Many, Milliseconds, Isolated)"]
    E2E --> INT --> UNIT
```

> **Modern Shift — JUnit 6.1.3 Unifies JUnit 5:**  
> **JUnit 6** (`6.1.3`, Dec 2026) sets a **Java 17+ baseline** and unifies Platform, Jupiter, and Vintage under a single version number (`org.junit:junit-bom:6.1.3`)—simplifying BOM management across Spring Boot 4.x projects!

- **JUnit 6 vs. TestNG:** **JUnit 6** is the overwhelming default for Spring Boot, Kotlin, and Quarkus (`@ParameterizedTest`, extensions, native Spring integration). **TestNG** remains common primarily in legacy QA/Selenium suites requiring complex XML suite groups and parallel method orchestration.
- **Integration Testing with Testcontainers:** Replace inaccurate H2 in-memory substitutes with **real disposable PostgreSQL, Redis, or Kafka Docker containers** started per test run (`@ServiceConnection` in Spring Boot!) so SQL dialects, migrations, and Kafka serialization match production!
- **API Testing:** Use **`MockMvc`** (controller slice via `@WebMvcTest`), **`RestAssured`** / Spring **`RestTestClient`**, or OpenAPI schema validation to assert status codes, error envelopes, and auth rules.

## 6.4 Coverage, SonarQube, Static Analysis, and SCA (Topics 15–18)

| Layer | Standard Tool | Gate Purpose |
| :--- | :--- | :--- |
| **Test Coverage** | **JaCoCo `0.8.16`** | Line & branch coverage gates (target `>= 75–80%` on business logic; **avoid chasing 100%** via getter/DTO noise!) |
| **Code Quality & SAST** | **SonarQube Server `2026.6` / `2026.5 LTA`** | *Clean as You Code* quality gates (new-code bugs=0, vulns=0, hotspots reviewed, coverage >=80%, duplication <3%) |
| **Bytecode/Style Lint** | SpotBugs / Checkstyle / PMD | Catch null dereferences, resource leaks, style drift during `mvn verify` |
| **SCA (Dependency CVEs)** | **Trivy `fs`**, OWASP Dependency-Check, Dependabot | Flag known CVEs in transitive JARs / `pom.xml` / `uv.lock` / `package-lock.json` before release! |

```bash
# Run SonarQube analysis locally / in CI against Maven reactor
mvn -B verify org.sonarsource.scanner.maven:sonar-maven-plugin:sonar \
  -Dsonar.projectKey=nexusflow-backend \
  -Dsonar.host.url="${SONAR_HOST_URL}" \
  -Dsonar.token="${SONAR_TOKEN}"
```

## 6.5 Artifact Repositories & Build Reproducibility (Topics 19–20)

**Never deploy JARs/wheels directly from developer laptops!** Publish signed, immutable versioned artifacts once from CI into a centralized repository (**GitHub Packages**, **AWS CodeArtifact**, **Sonatype Nexus**, or **JFrog Artifactory**):
- **Release (`1.2.0`):** immutable — overwrite forbidden!
- **Snapshot (`1.3.0-SNAPSHOT`):** mutable dev builds only; **never deploy SNAPSHOTs to production!**
- **Reproducibility Checklist:** Pin Wrapper (`mvnw`/`gradlew`), pin plugin versions explicitly (no `LATEST`), commit `project.build.outputTimestamp`, use Maven Enforcer (`dependencyConvergence`), archive SHA-256 checksums & SBOM (Phase 15!).
