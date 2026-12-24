# NexusFlow Containerized Full Stack — Phase 09 Project

Docker Compose Spec stack (no obsolete `version:`!) combining **NGINX 1.30**, **Spring Boot**, **PostgreSQL 18** (`/var/lib/postgresql`), **Redis 8.2**, and **Apache Kafka 4.2.0 (KRaft, ZooKeeper-free)** with segmented networks (`internal: true` data tier), non-root `USER 10001:10001`, `read_only: true`, `cap_drop: [ALL]`, BuildKit cache mounts, and JVM `MaxRAMPercentage`.

```bash
cp .env.example .env
python scripts/validate_docker_stack.py
python -m unittest discover -s tests -v
# On a Docker Engine v29+ host:
docker compose config
docker compose up --build -d
```
