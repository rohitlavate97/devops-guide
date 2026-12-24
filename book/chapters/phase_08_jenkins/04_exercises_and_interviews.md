# Phase 08 (Part 4) — Practical Exercises and Interview Preparation

## 8.6 Practical Exercises (Section H)
- **Beginner:** (1) Boot `docker compose up -d` and verify `numExecutors: 0` in UI; (2) write a 3-stage Declarative `Jenkinsfile` with `post { always {} }`; (3) explain `agent none` vs stage-level agents; (4) configure `logRotator` retention.
- **Intermediate:** (5) Add a `when { changeRequest() }` branch check and `parallel` test stages; (6) replace a Groovy double-quoted secret `sh "..."` with safe single-quoted `sh '...'`; (7) configure GitHub HMAC webhook delivery; (8) add `plugins.txt` pinning inside a custom Jenkins Dockerfile.
- **Advanced:** (9) Deploy Jenkins on Kubernetes with Helm + ephemeral pod agents (Phase 12); (10) back up & restore `JENKINS_HOME` (excluding `workspace/`) and rebuild from JCasC in `< 10 min`; (11) wire GitHub Actions PR CI calling a Jenkins release endpoint; (12) enforce shared-library approvals with `CODEOWNERS` + Jenkins Groovy Sandbox.

## 8.7 Interview Preparation (Section I)
1. **Why MUST `numExecutors` be `0` on the controller?** Building on the controller lets arbitrary build scripts read `JENKINS_HOME`, `secrets/master.key`, and every credential across all teams!
2. **Why single-quote `sh 'curl -H "Bearer $TOKEN"'` instead of double-quoting?** Groovy interpolates `${TOKEN}` *before* passing the script to shell, printing plaintext secrets and breaking CPS masking; single quotes let the shell read the masked environment variable safely.
3. **Declarative vs. Scripted pipelines?** Declarative provides a validated, uniform schema ideal for 90%+ of service repos; Scripted Groovy powers flexible helpers inside Shared Libraries (`vars/*.groovy`).
4. **Why pin `@Library('lib@v1.0.0')` instead of `@main`?** Unpinned libraries allow a single commit to silently alter or break hundreds of enterprise pipelines simultaneously.
5. **What is JCasC?** *Jenkins Configuration as Code* declaratively defines security, RBAC, libraries, clouds, and env vars in Git-reviewed YAML so controllers are disposable and reproducible.
6. **Why avoid mounting `/var/run/docker.sock` inside Jenkins agents?** Any build can spawn a `--privileged -v /:/host` container and gain full root on the underlying node.
7. **Jenkins LTS Java requirement in late 2026?** Jenkins `2.580.3` requires **OpenJDK 21 or OpenJDK 25** (Java 17 support ended after `2.541.x`!).
8. **How do Jenkins & GitHub Actions coexist?** GHA handles PR CI, CodeQL, Dependabot, and cloud OIDC; Jenkins handles air-gapped on-prem or legacy Groovy release orchestration until migrated.
