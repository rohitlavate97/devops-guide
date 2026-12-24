# Phase 09 (Part 3) — Industry Project 09: Full-Stack Containerized NexusFlow

## Architecture & Network Segmentation

```mermaid
flowchart TB
    USR["Client (127.0.0.1:8080)"] --> NGX["nginx:1.30-alpine (edge-net, read_only, cap_drop ALL)"]
    NGX --> APP["Spring Boot 4.2.1 / Java 25 (UID 10001, edge-net + data-net)"]
    APP --> PG[("postgres:18-alpine (data-net internal, /var/lib/postgresql)")]
    APP --> RD[("redis:8.2-alpine (data-net internal, AOF)")]
    APP --> KF["apache/kafka:4.2.0 KRaft (data-net internal, zero ZooKeeper)"]
```

```text
projects/phase-09-docker-stack/
├── .dockerignore                  # Blocks .git, .env, target/, secrets
├── .env.example                   # Sample required POSTGRES_PASSWORD & KAFKA_CLUSTER_ID
├── Dockerfile.spring              # BuildKit multi-stage Java 25 / Spring Boot 4.2.1
├── docker-compose.yml             # 5-service segmented Compose Spec stack
├── nginx/default.conf             # Reverse proxy routing to order-service:8081
├── scripts/validate_docker_stack.py
└── tests/test_docker_stack.py
```

## Complete Companion Dockerfile (`projects/phase-09-docker-stack/Dockerfile.spring`)

```dockerfile
# Multi-stage hardened Spring Boot 4.2.1 / Java 25 Dockerfile (BuildKit cache + non-root + JRE)
# syntax=docker/dockerfile:1.7

FROM maven:3.9.16-eclipse-temurin-25 AS builder
WORKDIR /build
COPY projects/phase-02-nginx-reverse-proxy/spring-boot/order-service/pom.xml ./pom.xml
RUN --mount=type=cache,target=/root/.m2 mvn -B -q dependency:go-offline || true
COPY projects/phase-02-nginx-reverse-proxy/spring-boot/order-service/src ./src
RUN --mount=type=cache,target=/root/.m2 mvn -B -DskipTests package

FROM eclipse-temurin:25-jre-alpine AS runtime
RUN addgroup -g 10001 -S nexus && adduser -u 10001 -S nexus -G nexus
WORKDIR /app
COPY --from=builder --chown=10001:10001 /build/target/*.jar /app/app.jar
USER 10001:10001
EXPOSE 8081
ENV SERVER_ADDRESS=0.0.0.0 \
    JAVA_TOOL_OPTIONS="-XX:MaxRAMPercentage=75.0 -XX:+ExitOnOutOfMemoryError"
HEALTHCHECK --interval=15s --timeout=3s --start-period=20s --retries=3 \
  CMD wget -qO- http://127.0.0.1:8081/actuator/health || exit 1
ENTRYPOINT ["java", "-jar", "/app/app.jar"]
```

## Execution, Validation & Failure Simulation

```bash
# Offline policy validation & unit tests (runs without Docker daemon!)
python projects/phase-09-docker-stack/scripts/validate_docker_stack.py
python -m unittest discover -s projects/phase-09-docker-stack/tests -v

# Live Docker Engine execution (run on Docker Desktop / Linux host)
cp projects/phase-09-docker-stack/.env.example projects/phase-09-docker-stack/.env
docker compose -f projects/phase-09-docker-stack/docker-compose.yml config --quiet
docker compose -f projects/phase-09-docker-stack/docker-compose.yml up --build -d
docker compose -f projects/phase-09-docker-stack/docker-compose.yml ps
```

- **Failure Simulation Drill:** Remove `SERVER_ADDRESS=0.0.0.0` or lower `order-service` memory limit to `64M` in a staging override, observe unhealthy restart / OOM exit `137`, then restore.
- **Note on Compose Postgres Password:** `POSTGRES_PASSWORD:?Set POSTGRES_PASSWORD in .env` fails fast with an explicit error instead of silently booting with a weak default password!
