# Phase 06 (Part 4) — Industry Project 06: NexusFlow Multi-Module Build & Testing System

> **Project Directory:** `projects/phase-06-spring-build-testing/`  
> **Verified Baseline:** **Apache Maven `3.9.16`**, **JDK `21.0.12.1 LTS`** (compatible with Java 25 LTS), **JUnit `6.1.3`**, **JaCoCo `0.8.16`**, **SonarQube `2026.5 LTA` / `2026.6`**, **Gradle `9.9.4`** comparison

---

## 1–2. Business Scenario & Problem
As **NexusFlow** grows into shared domain libraries (`nexus-common`) plus multiple microservices (`order-service`, `catalog-service`), duplicate `Money` math causes rounding drift, builds fail unpredictably across laptops due to unpinned plugins, and CVEs or low-coverage code slip into `main`.

## 3–6. Objectives, Requirements & Technology Selection
- Multi-module Maven reactor (`nexus-common`, `order-service`, `catalog-service`) with centralized BOM (`junit-bom:6.1.3`), `<project.build.outputTimestamp>`, `maven-enforcer-plugin` (`dependencyConvergence`), **Surefire (`*Test`)** + **Failsafe (`*IT`)**, **JaCoCo `0.8.16`** (`>= 80%` line ratio), `-Psecurity` OWASP profile (`failBuildOnCVSS=7`), **SonarQube** config (`sonar.qualitygate.wait=true`, token via env only), and a **Gradle 9.9.4 Kotlin DSL** equivalent (`gradle-alt/build.gradle.kts`).

## 7–8. Architecture Diagram

```mermaid
flowchart LR
    PAR["Parent Reactor pom.xml (BOM + Enforcer + JaCoCo 0.8.16 + Reproducible Timestamp)"]
    COM["nexus-common (Money record)"]
    ORD["order-service (OrderCalculator)"]
    CAT["catalog-service (CatalogPricing)"]
    PAR --> COM
    COM --> ORD & CAT
    ORD & CAT --> GATE["mvn -B -T 1C verify (Surefire + Failsafe + JaCoCo >=80% + SonarQube)"]
    GATE --> SEC["-Psecurity (OWASP failBuildOnCVSS >= 7) -> Artifact Repo"]
```

## 9–15. Layout, Installation & Execution
```text
projects/phase-06-spring-build-testing/
├── pom.xml | sonar-project.properties | README.md
├── nexus-common/    (pom.xml, Money.java, MoneyTest.java)
├── order-service/   (pom.xml, OrderCalculator.java, OrderCalculatorTest.java)
├── catalog-service/ (pom.xml, CatalogPricing.java, CatalogPricingTest.java)
├── gradle-alt/build.gradle.kts
├── scripts/validate_maven_project.py
└── tests/test_build_project.py
```
```bash
python3 scripts/validate_maven_project.py
python3 -m unittest discover -s tests -v
mvn -B -T 1C verify          # Requires Maven Central access
mvn -B -Psecurity verify     # Adds OWASP Dependency-Check CVE gate
```

## 16. Testing & Validation
- Verified locally with **Apache Maven `3.9.16`** + **Eclipse Adoptium JDK `21.0.12.1`**:
  - `validate_maven_project.py`: **OK** (XML well-formedness, reproducible timestamp, JUnit `6.1.3`, JaCoCo `0.8.16`, Enforcer, SonarQube token hygiene).
  - `test_build_project.py`: compiles all 3 production Java modules cleanly using `javac --release 21`.
  - *(Note: full `mvn verify` with JUnit 6.1.3/JaCoCo/SonarQube/OWASP downloads runs in CI/online environments — automated in **Phase 07**!)*

## 17–24. Failures, Security, Cost, Deployment & Interview Talking Points
- **Failure drills:** drop line coverage below 80% → JaCoCo `check` fails `verify`; introduce conflicting transitive version → Enforcer `dependencyConvergence` fails fast; commit `sonar.token=` → validator blocks.
- **Cost & deployment:** **$0** open-source build stack; publish immutable release JARs once to **GitHub Packages / AWS CodeArtifact** (never from laptops!).
- **Interview highlight:** Explain why *Surefire* vs *Failsafe* separation matters, how *Maven Enforcer* prevents runtime `NoSuchMethodError` JAR hell, *Clean as You Code* in SonarQube, and Maven vs Gradle 9 build-cache trade-offs.
