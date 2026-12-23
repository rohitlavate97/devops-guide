# Phase 07 (Part 4) — Subsection D: CI for Java, Python/FastAPI, React/Angular, and AI/ML

## 7.5 Four Stack-Specific CI Blueprints

| Stack | Runtime Setup Action | Key CI Stages | Critical Cache / Artifact |
| :--- | :--- | :--- | :--- |
| **Java & Spring Boot** | `actions/setup-java@v6` (`temurin`, `25`/`21`, `cache: maven`) | `./mvnw -B verify` (JUnit 6 / TestNG, Failsafe ITs, JaCoCo, SonarQube, JAR) | `~/.m2/repository`, JAR + JaCoCo XML |
| **Python & FastAPI** | `actions/setup-python@v7` (`3.13`/`3.14`) + `uv` | `uv sync --frozen`, `ruff check`, `mypy`/`pyright`, `pytest --cov`, wheel build | `uv` cache, coverage XML, `.whl` |
| **React & Angular** | `actions/setup-node@v7` (`22`/`24`, npm cache built-in; or `pnpm`) | `npm ci` / `pnpm install --frozen-lockfile`, lint, typecheck, unit tests, `build` | npm/pnpm store, `dist/` bundle |
| **AI & Machine Learning** | `actions/setup-python@v7` + `uv` | Data schema validation, unit tests, **eval-set threshold gate**, MLflow tracking URI, model artifact hash | Model card + eval metrics JSON (`upload-artifact`) |

> **Remember `setup-node@v7` Breaking Change:** Legacy `NODE_AUTH_TOKEN` implicit fallback was removed—pass registry tokens explicitly if publishing private npm packages!

> **AI CI Cost & Determinism Rule:** Never run full GPU fine-tuning or expensive live LLM calls on every PR commit! Use **mocked/cached VCR fixtures** + **small golden evaluation slices** on PRs, and schedule heavy live eval/MLflow runs nightly (`schedule`) or on release tags (`release`).
