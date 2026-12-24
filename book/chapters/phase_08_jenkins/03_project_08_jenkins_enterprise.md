# Phase 08 (Part 3) — Industry Project 08: Enterprise Jenkins Pipeline for Spring Boot Microservices

> **Project Directory:** `projects/phase-08-jenkins-enterprise/`  
> **Verified Baseline:** **Jenkins LTS `2.580.3`** (OpenJDK 21/25), **Maven `3.9.16`**, JCasC, Kubernetes ephemeral pod agents

- **Business Scenario & Problem:** Enterprises with regulated networks or legacy Groovy investments need standardized Spring Boot CI/CD without click-ops Freestyle jobs, insecure controller builds, or secret leakage in double-quoted Groovy `sh` steps.
- **Architecture:** Thin microservice `Jenkinsfile` → pinned `@Library('nexus-shared-lib@v1.0.0')` → **JCasC** controller (`numExecutors: 0`, RBAC) → ephemeral non-root **Kubernetes pod agent** (`maven:3.9.16-eclipse-temurin-21` + `trivy`) → parallel SonarQube & Trivy gates → `main`-only publish → `cleanWs()`.
- **Deliverables:** `Jenkinsfile`, `vars/nexusSpringPipeline.groovy`, `casc/jenkins.yaml`, `k8s/agent-pod.yaml`, `docker-compose.yml` (`127.0.0.1:8088`), `scripts/validate_jenkins_repo.py`, `tests/test_jenkins_project.py`.
- **Lab Verification:** Run `docker compose up -d` on a Docker host for live JCasC UI (`127.0.0.1:8088`); offline validation runs `validate_jenkins_repo.py` and `test_jenkins_project.py`.
