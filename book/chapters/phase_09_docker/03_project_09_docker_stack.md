# Phase 09 (Part 3) — Industry Project 09: Containerized Full Stack (`projects/phase-09-docker-stack/`)

- **Services:** **NGINX `1.30-alpine`** (`edge-net` only), **Spring Boot 4.2.1 / Java 25** (`order-service`, `edge-net` + `data-net`, non-root `10001:10001`, `read_only: true`, `cap_drop: [ALL]`), **PostgreSQL `18-alpine`** (mounted at **`/var/lib/postgresql`** — *NOT* `/data`!), **Redis `8.2-alpine`** (Valkey drop-in noted), **Apache Kafka `4.2.0`** (KRaft mode with `CLUSTER_ID`, ZooKeeper-free!).
- **Network Segmentation Diagram:**

```mermaid
flowchart LR
    EXT["Host 127.0.0.1:8080"] --> NGX["nginx:1.30-alpine (edge-net)"]
    NGX --> APP["order-service (edge-net + data-net, USER 10001)"]
    APP --> PG["postgres:18-alpine (data-net internal:true, /var/lib/postgresql)"]
    APP --> RD["redis:8.2-alpine (data-net internal:true)"]
    APP --> KF["apache/kafka:4.2.0 KRaft (data-net internal:true)"]
```

- **Note on `SERVER_ADDRESS=0.0.0.0`:** In Phase 02 on bare Linux VMs, Spring Boot bound `127.0.0.1`; inside a Docker container, binding `127.0.0.1` blocks traffic arriving from the Nginx container over `edge-net`—so `Dockerfile.spring` overrides `SERVER_ADDRESS=0.0.0.0` while `data-net` stays `internal: true`!
- **Run & Validate:** `cp .env.example .env && docker compose config && docker compose up --build -d` (on Docker Engine v29+ host). Offline check: `python scripts/validate_docker_stack.py && python -m unittest discover -s tests -v`.
