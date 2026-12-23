# Phase 06 — Build Automation and Application Testing Infrastructure

> **Verified Phase 06 Baseline (December 2026):**  
> **Apache Maven:** **`3.9.16`** (active LTS; verified locally!) | `3.10.3` stable | `4.0.0-rc-7` preview  
> **Gradle:** **`9.9.4`** (Kotlin DSL + Groovy 4.0)  
> **Testing & Quality:** **JUnit `6.1.3`** (unified Platform/Jupiter/Vintage, Java 17+ baseline), **JaCoCo `0.8.16`**, **SonarQube Server `2026.6`** / **`2026.5 LTA`**  
> **Application Baseline:** **Spring Boot `4.2.1`** — **Java 25 LTS** target (compatible with **JDK 21.0.12 LTS** verified locally!)  
> **Phase Project:** `projects/phase-06-spring-build-testing/` — *NexusFlow Multi-Module Build & Testing System*

---

## 6.1 Build Automation Fundamentals & Maven Architecture (Topics 1–8)

### A. Fundamentals

Manual `javac` calls collapse the moment a backend pulls in 80 transitive libraries, generates code, runs unit/integration tests, checks coverage, scans CVEs, and packages an executable fat JAR. **Build automation** turns source code into **repeatable, testable, versioned artifacts** identically on every developer laptop and CI runner.

### B. Maven Lifecycles & Reactor Flow

```mermaid
flowchart LR
    V["validate"] --> C["compile"]
    C --> T["test (Surefire: *Test.java)"]
    T --> P["package (JAR / Boot Uber-JAR)"]
    P --> IT["integration-test (Failsafe: *IT.java)"]
    IT --> VER["verify (JaCoCo gate / Enforcer / SCA)"]
    VER --> INS["install (~/.m2 local repo)"]
    INS --> DEP["deploy (Nexus / CodeArtifact / GH Packages)"]
```

- **Three built-in lifecycles:** `clean` (wipe `target/`), `default` (above), `site` (docs/reports).
- **Wrapper (`mvnw`):** Pins the exact Maven version per repo—never rely on whatever `mvn` happens to be installed on a CI runner!
- **Dependency Management & BOMs:** Declare versions once inside `<dependencyManagement>` (or import `spring-boot-dependencies` BOM) so child modules omit duplicate versions and avoid transitive version drift. Use **scopes** deliberately: `compile`, `provided` (provided by container), `runtime`, `test`.
- **Key Plugins:**
  - `maven-surefire-plugin` — fast unit tests (`*Test.java`) in `test` phase.
  - `maven-failsafe-plugin` — integration tests (`*IT.java`) in `integration-test`/`verify` phases (guarantees teardown even if a test fails!).
  - `maven-enforcer-plugin` — enforces Java version, Maven version, and **dependency convergence** (catches conflicting transitive JARs at build time!).
  - `jacoco-maven-plugin` (`0.8.16`) — bytecode instrumentation + hard coverage gate (`verify`).
- **Maven Profiles (`-P`):** Toggle optional slow tasks (`-Psecurity`, `-Pit-tests`) without cluttering default developer builds.
- **Multi-Module Reactor:** Parent aggregator POM (`<packaging>pom</packaging>`) declares `<modules>` (`nexus-common`, `order-service`, `catalog-service`); Maven builds the topological dependency graph and supports parallel builds (`./mvnw -T 1C verify`)!

## 6.2 Gradle 9.9.4 Fundamentals & Build Optimization (Topics 9–10)

**Gradle 9.9.4** (Kotlin DSL `build.gradle.kts` + Groovy 4.0) executes a **task DAG** with **incremental up-to-date checks**, **local/remote build cache** (skips recompiling unchanged subprojects by hashing inputs!), and **configuration cache** (caches the task graph across builds). Always commit `./gradlew` + `gradle/wrapper/gradle-wrapper.properties` + dependency lockfiles.

```kotlin
// Minimal Gradle 9.9.4 Kotlin DSL snippet (build.gradle.kts)
plugins {
    java
    jacoco
    id("org.springframework.boot") version "4.2.1"
    id("io.spring.dependency-management") version "1.1.7"
}
java { toolchain { languageVersion = JavaLanguageVersion.of(25) } }
tasks.test { useJUnitPlatform(); finalizedBy(tasks.jacocoTestReport) }
```

**Top Build Optimizations (Maven & Gradle):**
1. Parallelize independent modules (`mvn -T 1C` / Gradle `--parallel`).
2. Warm CI dependency caches (`~/.m2/repository` or `~/.gradle/caches` — implemented in **Phase 07**!).
3. Separate fast **unit tests** (`< 30s` on every save) from **integration tests** (`verify` / PR gate).
4. Enable reproducible timestamps: `<project.build.outputTimestamp>2026-12-23T00:00:00Z</project.build.outputTimestamp>`.
