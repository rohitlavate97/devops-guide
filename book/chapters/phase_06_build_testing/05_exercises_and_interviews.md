# Phase 06 (Part 5) — Practical Exercises and Interview Preparation

## 6.9 Practical Exercises (Section H)
- **Beginner:** (1) Run `mvn -v` and inspect `mvn help:effective-pom`; (2) explain `compile` vs `provided` vs `test` scope; (3) write a JUnit 6 `@ParameterizedTest` covering `Money.add()`; (4) compare Maven `pom.xml` with `gradle-alt/build.gradle.kts`.
- **Intermediate:** (5) Add a JaCoCo `BRANCH` coverage minimum of `0.70`; (6) trigger a Maven Enforcer failure by requesting an old Java range; (7) add a `@WebMvcTest` or `MockMvc` slice test for `OrderController` (from Phase 02); (8) run `trivy fs .` locally or in CI.
- **Advanced:** (9) Add a **Testcontainers PostgreSQL** `*IT.java` run via `maven-failsafe-plugin`; (10) stand up SonarQube LTA in Docker and enforce a PR Quality Gate; (11) verify bit-identical SHA-256 checksums across two consecutive Maven builds using `project.build.outputTimestamp`; (12) publish a release JAR to GitHub Packages / CodeArtifact from CI only.

## 6.10 Interview Preparation (Section I)
1. **Maven `test` vs. `verify`?** `test` runs Surefire unit tests only; `verify` runs `package` → `integration-test` (Failsafe) → post-checks (JaCoCo coverage, Enforcer, SpotBugs, Sonar prep). Always use `verify` in CI!
2. **Why commit `mvnw` / `gradlew`?** Guarantees identical build-tool versions on every laptop and CI runner—eliminating "works on my machine" plugin drift.
3. **What causes `NoSuchMethodError` in production JARs?** Transitive dependency version conflict! Catch it at build time via Maven Enforcer **`dependencyConvergence`** and BOM alignment.
4. **Why separate Surefire (`*Test`) and Failsafe (`*IT`)?** Surefire aborts immediately during `test`; Failsafe guarantees `post-integration-test` teardown (stopping Testcontainers!) even when an integration test fails, then fails in `verify`.
5. **What is *Clean as You Code* in SonarQube?** Enforces strict quality gates on *new/modified code* (0 bugs/vulns, >=80% coverage, <3% duplication) so teams improve continuously without getting blocked by 10-year-old legacy files.
6. **Maven vs. Gradle 9?** Maven offers stricter conventions and lower upgrade churn; Gradle 9.9 offers faster incremental builds via build cache & configuration cache plus strong Kotlin DSL ergonomics.
7. **Why avoid H2 in-memory DBs for integration tests?** H2 diverges from PostgreSQL SQL dialect, JSONB, locking, and Flyway migrations—**Testcontainers** runs real disposable PostgreSQL so prod bugs surface in CI!
8. **SNAPSHOT vs. Release artifacts?** SNAPSHOTs are mutable dev builds; Releases are immutable versioned artifacts deployed once and promoted dev → staging → prod.
