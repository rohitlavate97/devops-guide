# Phase 02 (Part 5) — Industry Project 02: NexusFlow Edge Gateway (Nginx 1.30 + Spring Boot 4.2)

> **Project Directory:** `projects/phase-02-nginx-reverse-proxy/`  
> **Builds On:** Phase 01 hardened Ubuntu 26.04 / 24.04 node (`systemd` sandboxing, `nexusops`, `syshealth.sh`, OpenSSH hardening)  
> **Verified Baseline:** **NGINX 1.30.x** (`http2 on;`), **OpenSSL 3.5 LTS** (TLS 1.3), **Java 25 LTS / Spring Boot 4.2.1**, **`nftables`**, **WireGuard**

---

## 1. Business Scenario

**NexusFlow** now runs two distinct Spring Boot microservices—**`order-service`** (2 replicas for redundancy on `127.0.0.1:8081` & `8082`) and **`catalog-service`** (`127.0.0.1:8083`)—plus an upcoming FastAPI/vLLM streaming AI endpoint (`127.0.0.1:8000`). Exposing raw JVM ports over plaintext HTTP is unacceptable for production customers, browsers, and compliance audits.

## 2. Business Problem

1. Clients cannot reach multiple services cleanly over a single canonical HTTPS domain (`api.nexusflow.example:443`).
2. Plain HTTP exposes tokens, payloads, and credentials on the wire.
3. Without a reverse proxy, Spring Boot `/actuator` endpoints risk public exposure, non-idempotent requests suffer poor failover, and spoofed `X-Forwarded-For` headers bypass IP rate limits and audit logs.
4. Opening new TCP connections per request risks `TIME_WAIT` port exhaustion under burst traffic.
5. Future LLM token streaming breaks if default proxy response buffering stays enabled.

## 3. Project Objectives

Deploy a production-grade **NGINX 1.30** L7 edge gateway that:
- Terminates **TLS 1.3 / TLS 1.2** with modern **HTTP/2** (`http2 on;`) and optional **HTTP/3 QUIC** readiness.
- Routes `/api/v1/orders`, `/api/v1/catalog`, `/api/v1/ai/stream`, and `/healthz` cleanly while returning `403` on `/actuator` and `/metrics`, `404` on unknown routes, and `444` on unknown `Host` headers.
- Sanitizes `X-Forwarded-*` and RFC 7239 `Forwarded` headers at the edge and integrates with **Spring Boot 4.2 `server.request.header.forwarded.strategy: web-server`**.
- Reuses upstream TCP sockets via `keepalive` + `least_conn` load balancing.
- Protects backend ports via **`127.0.0.1` loopback binding** + **`nftables` default-drop firewall** + **WireGuard admin VPN template**.

## 4. Functional Requirements

| ID | Requirement | Component |
| :--- | :--- | :--- |
| FR-01 | Canonical HTTP→HTTPS `301` redirect preserving `/.well-known/acme-challenge/` | `nginx/conf.d/nexusflow.conf` |
| FR-02 | Modern TLS 1.3/1.2 + `http2 on;` + HSTS/security headers | `nginx/snippets/tls-params.conf`, `security-headers.conf` |
| FR-03 | `least_conn` + `keepalive` upstreams across `order-service` ×2 & `catalog-service` | `nginx/conf.d/nexusflow.conf` |
| FR-04 | Anti-spoofing `X-Forwarded-*` & `X-Request-ID` propagation | `nginx/snippets/proxy-common.conf` |
| FR-05 | Unbuffered SSE/LLM streaming route (`proxy_buffering off; proxy_read_timeout 300s;`) | `nginx/conf.d/nexusflow.conf` |
| FR-06 | Structured JSON access log (`$request_time` vs `$upstream_response_time`) | `nginx/nginx.conf` |
| FR-07 | Spring Boot 4.2 microservices honoring `X-Forwarded-Proto` safely | `spring-boot/order-service`, `catalog-service` |
| FR-08 | Offline config/security validator + zero-dependency mock cluster + unit tests | `scripts/`, `tests/` |

## 5. Non-Functional Requirements

- **Security:** `server_tokens off;`, TLS 1.0/1.1 disabled, `/actuator` & `/metrics` denied externally, `nftables` `policy drop`, `systemd` sandboxing override on `nginx.service`, `0600` private keys.
- **Performance:** `worker_processes auto;`, `worker_connections 4096;`, `keepalive 32;`, gzip for JSON/text, `epoll` event loop.
- **Availability:** Zero-downtime reloads (`nginx -t && systemctl reload nginx`), passive upstream failover (`max_fails=3 fail_timeout=15s`).
- **Observability:** Correlation ID (`$nexus_req_id`) echoed to clients, forwarded to Spring Boot, and written into JSON access logs.

## 6. Technology Selection

- **NGINX 1.30.x stable** (over HAProxy/Envoy here for simplicity, static/HTTP excellence, and ubiquitous ops familiarity; Envoy introduced in Phases 12/18).
- **OpenSSL 3.5 LTS** (modern TLS 1.3 AEAD ciphers, ECDSA P-256 lab certs).
- **Java 25 LTS / Spring Boot 4.2.1** (recurring **NexusFlow** stack using unified `server.request.header.forwarded`).
- **`nftables`** (default Linux firewall on Ubuntu 26.04) + **WireGuard** (admin-only VPN template).

## 7. Architecture Diagram

```mermaid
flowchart LR
    C["Browser / curl / Mobile Client"] -- "HTTPS :443 (TLS 1.3 + HTTP/2)" --> NFT["nftables Edge Firewall (policy drop; allow 80/443/22/51820)"]
    ADM["SRE Laptop (WireGuard wg0 :51820)"] -- "Encrypted Tunnel 10.99.0.0/24" --> NFT
    NFT --> NGX["NGINX 1.30 Reverse Proxy (systemd sandboxed, json_edge logs)"]

    NGX -- "/healthz (200 JSON)" --> NGX
    NGX -- "/actuator or /metrics" --> DENY["403 Forbidden"]
    NGX -- "/api/v1/orders (least_conn + keepalive 32)" --> ORD1["order-01 (127.0.0.1:8081)"]
    NGX -- "/api/v1/orders" --> ORD2["order-02 (127.0.0.1:8082)"]
    NGX -- "/api/v1/catalog (keepalive 16)" --> CAT1["catalog-01 (127.0.0.1:8083)"]
    NGX -. "/api/v1/ai/stream (proxy_buffering off)" .-> AI["FastAPI / vLLM Stub (127.0.0.1:8000, Phase 17-18)"]
```

#### Request Correlation & Header-Sanitization Flow

```mermaid
sequenceDiagram
    participant Client as "Client (Spoof attempt: X-Forwarded-For: 1.2.3.4)"
    participant Edge as "NGINX 1.30"
    participant SB as "Spring Boot 4.2 (order-01 :8081)"

    Client->>Edge: GET /api/v1/orders (TLS 1.3, spoofed XFF)
    Edge->>Edge: Overwrite X-Forwarded-For=$remote_addr, X-Forwarded-Proto=https, clear Forwarded=""
    Edge->>Edge: Generate/pass X-Request-ID ($nexus_req_id)
    Edge->>SB: HTTP/1.1 keep-alive GET /api/v1/orders
    SB->>SB: web-server strategy parses trusted X-Forwarded-Proto -> isSecure()=true
    SB-->>Edge: 200 OK JSON (instance=order-01, scheme=https, req_id)
    Edge-->>Client: 200 OK + HSTS + nosniff + X-Request-ID
```

## 8. Architecture Explanation

- **Public port discipline:** Only ports `80` (redirect + ACME), `443` (HTTPS), `22` (SSH — later moved strictly behind `wg0` or SSM), and `51820/udp` (WireGuard) are open. Direct TCP probes to `8000` and `8081–8083` are both unreachable (loopback bind) *and* dropped at `nftables`.
- **`add_header` gotcha prevented:** Notice `nexusflow.conf` keeps all shared headers in `security-headers.conf` at the `server` block (locations never introduce ad-hoc `add_header` calls without re-including the snippet!).
- **Spring Boot 4.2 compatibility:** Using `server.request.header.forwarded.strategy: web-server` (Tomcat `RemoteIpValve`) avoids setting the deprecated `server.forward-headers-strategy` alongside it (which fails startup!).

## 9. Infrastructure Requirements

- **Local offline validation:** Python 3.12+ and GNU Bash 5.2+ (no root, no Maven required if using `scripts/mock_backends.py`).
- **Lab VM (`nexus-app-01`):** Ubuntu 26.04 LTS (or 24.04), 2 vCPU, 4 GB RAM, 25 GB disk, Nginx 1.30 (or distro package — check `nginx -v`!), OpenSSL 3.5+, JDK 25 & Maven 3.9+ for full Spring Boot execution.

## 10. Complete Folder Structure

```text
projects/phase-02-nginx-reverse-proxy/
├── README.md
├── Makefile
├── nginx/
│   ├── nginx.conf
│   ├── conf.d/
│   │   └── nexusflow.conf
│   └── snippets/
│       ├── tls-params.conf
│       ├── security-headers.conf
│       └── proxy-common.conf
├── firewall/
│   └── nftables-edge.conf
├── vpn/
│   └── wg0.conf.example
├── systemd/
│   └── nginx-override.conf
├── spring-boot/
│   ├── order-service/     (pom.xml, application.yml, OrderServiceApplication.java)
│   └── catalog-service/   (pom.xml, application.yml, CatalogServiceApplication.java)
├── scripts/
│   ├── generate_dev_certs.sh
│   ├── net_diag.sh
│   ├── test_nginx_config.py
│   └── mock_backends.py
└── tests/
    └── test_proxy_config.py
```

## 11. Installation Instructions (Ubuntu 26.04 / 24.04 Lab VM)

```bash
# 1. Install Nginx, OpenSSL, nftables (check nginx -v >= 1.25.1 for `http2 on;`)
sudo apt-get update && sudo apt-get install -y nginx openssl nftables wireguard-tools jq curl dnsutils mtr-tiny tcpdump

# 2. Copy configs & snippets (back up original /etc/nginx/nginx.conf first!)
sudo cp /etc/nginx/nginx.conf /etc/nginx/nginx.conf.orig
sudo cp nginx/nginx.conf /etc/nginx/nginx.conf
sudo cp nginx/snippets/*.conf /etc/nginx/snippets/
sudo cp nginx/conf.d/nexusflow.conf /etc/nginx/conf.d/
sudo rm -f /etc/nginx/sites-enabled/default

# 3. Generate lab ECDSA P-256 SAN cert (production uses certbot / Let's Encrypt!)
sudo bash scripts/generate_dev_certs.sh api.nexusflow.example /etc/nginx/ssl

# 4. Apply systemd override & validate BEFORE reload
sudo mkdir -p /etc/systemd/system/nginx.service.d
sudo cp systemd/nginx-override.conf /etc/systemd/system/nginx.service.d/override.conf
sudo systemctl daemon-reload
sudo nginx -t && sudo systemctl enable --now nginx && sudo systemctl reload nginx

# 5. Validate firewall syntax (DO NOT apply until SSH port is confirmed!)
sudo nft -c -f firewall/nftables-edge.conf
```

## 12. Complete Source Code & 13. Configuration Files

All complete, executable files live under `projects/phase-02-nginx-reverse-proxy/`:
- **Nginx:** `nginx/nginx.conf`, `nginx/conf.d/nexusflow.conf`, `nginx/snippets/{tls-params,security-headers,proxy-common}.conf`
- **Firewall & VPN & `systemd`:** `firewall/nftables-edge.conf`, `vpn/wg0.conf.example`, `systemd/nginx-override.conf`
- **Spring Boot 4.2.1 / Java 25:** `spring-boot/order-service/` & `spring-boot/catalog-service/` (`pom.xml`, `application.yml`, controllers returning `scheme_seen_by_spring`, `is_secure`, `instance`, `request_id`)
- **Automation & Testing:** `scripts/{generate_dev_certs.sh,net_diag.sh,test_nginx_config.py,mock_backends.py}`, `tests/test_proxy_config.py`

## 14. Step-by-Step Implementation & 15. Execution Commands

```bash
# Option A: Run zero-dependency Python mock backends locally (simulates 8081, 8082, 8083)
python3 projects/phase-02-nginx-reverse-proxy/scripts/mock_backends.py

# Option B: Build & launch actual Spring Boot 4.2 services (JDK 25 + Maven installed)
#   Terminal 1: SERVER_PORT=8081 INSTANCE_ID=order-01 mvn -f spring-boot/order-service/pom.xml spring-boot:run
#   Terminal 2: SERVER_PORT=8082 INSTANCE_ID=order-02 mvn -f spring-boot/order-service/pom.xml spring-boot:run
#   Terminal 3: SERVER_PORT=8083 INSTANCE_ID=catalog-01 mvn -f spring-boot/catalog-service/pom.xml spring-boot:run

# Verify TLS 1.3, HTTP/2, load balancing across order-01/order-02, anti-spoofing, and /actuator block:
curl -vk --http2 --resolve api.nexusflow.example:443:127.0.0.1 \
  -H "X-Forwarded-For: 1.2.3.4" -H "X-Forwarded-Proto: http" \
  https://api.nexusflow.example/api/v1/orders
curl -sk -o /dev/null -w "%{http_code}\n" --resolve api.nexusflow.example:443:127.0.0.1 \
  https://api.nexusflow.example/actuator/health    # Expect: 403!
curl -sk --resolve api.nexusflow.example:443:127.0.0.1 \
  https://api.nexusflow.example/healthz            # Expect: 200 JSON!
```

## 16. Testing and Validation

Verified offline execution against Python 3.12.10 & GNU Bash 5.3.20:

```text
OK: All Nginx 1.30, TLS, anti-spoofing, upstream, and Spring Boot 4.2 checks passed.
test_balanced_braces_checker ... ok
test_mock_backends_round_trip_and_forwarded_headers ... ok
test_nexusflow_vpc_cidr_non_overlapping ... ok
test_nftables_rules_present ... ok
test_static_nginx_and_spring_config ... ok
Ran 5 tests in 1.829s — OK
BASH_SYNTAX=0,0 (generate_dev_certs.sh, net_diag.sh)
```

*(Note: During development, our validator regex accidentally matched `TLSv1` inside `TLSv1.3` because `.` creates a `\b` word boundary; fixed via exact token matching against `{"SSLv2","SSLv3","TLSv1","TLSv1.0","TLSv1.1"}`. Live `nginx -t`, `nft -c`, `openssl req`, and `mvn spring-boot:run` run on your Ubuntu lab VM.)*

## 17. Failure Simulation Drills

1. **Single-Replica Failover:** Kill `order-01` (`8081`) and send 10 consecutive requests to `/api/v1/orders` → confirm `order-02` handles 100% after `proxy_next_upstream` retry (check `$upstream_addr` in `/var/log/nginx/access.log`!).
2. **All-Backends-Down (`502`):** Stop both `8081` & `8082` → confirm Nginx returns **`502 Bad Gateway`** while `/healthz` continues returning **`200`** (decoupled edge liveness!).
3. **Header-Spoofing Test:** Send `-H "X-Forwarded-Proto: http" -H "X-Forwarded-For: 198.51.100.99"` → confirm Spring Boot still reports `"scheme_seen_by_spring": "https"` and `"client_ip": "127.0.0.1"` (edge overwrote both!).
4. **Rate-Limit Trigger (`429`):** Fire 80 rapid requests (`seq 80 | xargs -P20 ...`) → confirm excess requests return `429 Too Many Requests`.

## 18. Troubleshooting

- **`502 Bad Gateway`:** Check `sudo tail -n 30 /var/log/nginx/error.log` for `Connection refused` (backend down or wrong port) or `Permission denied` (SELinux `httpd_can_network_connect` boolean on RHEL!).
- **`504 Gateway Timeout`:** Slow backend query or LLM inference exceeding `proxy_read_timeout`; inspect `$upstream_response_time` in JSON access logs.
- **Wrong redirect loop (`http://` → `https://` → `http://`):** Missing `X-Forwarded-Proto $scheme;` or missing Spring Boot `forwarded.strategy: web-server`.
- **`nginx: [warn] protocol options redefined` or deprecated `http2`:** Migrate to `http2 on;` directive (Nginx 1.25.1+/1.30).
- **Unknown host still hits site:** Verify `default_server` block returning `444` is loaded.

## 19. Security Implementation

- TLS 1.3/1.2 AEAD ciphers, `ssl_session_tickets off`, HSTS, `nosniff`, `DENY` framing, `server_tokens off`.
- Public `/actuator` and `/metrics` denied; unknown hosts dropped (`444`).
- Anti-spoofing overwrite on `X-Forwarded-*` + cleared RFC 7239 `Forwarded`.
- Loopback binding + `nftables` `policy drop` + rate-limited SSH + WireGuard admin VPN template.
- `systemd` drop-in (`NoNewPrivileges=true`, `PrivateTmp=true`, `ProtectHome=true`, `MemoryMax=768M`).

## 20. Performance Optimization

- Upstream `keepalive 32;` + `proxy_http_version 1.1;` + `Connection "";` eliminates per-request TCP handshakes and `TIME_WAIT` exhaustion.
- `least_conn` handles variable Spring Boot / AI query latencies better than naive round-robin.
- `gzip` reduces JSON payloads by ~65–80%; `worker_rlimit_nofile 65535` supports high concurrency.

## 21. Cost Analysis

- **Software license cost:** **$0** (NGINX 1.30 OSS, OpenSSL 3.5, `nftables`, WireGuard, Spring Boot).
- **Compute footprint:** Nginx handles several thousand RPS on **1 vCPU / < 100 MiB RAM**—runs comfortably co-located in labs or on minimal edge instances (`t3.small`/`t4g.small` equivalents in Phase 11) before scaling to managed ALB/NLB + EKS Ingress.

## 22. Production Deployment Strategy

1. Validate configs via `scripts/test_nginx_config.py` and `nginx -t` in CI (Phases 07–08).
2. Manage templates + TLS cert rotation via Ansible (Phase 05) or containers/K8s Ingress/Gateway API (Phases 09 & 12).
3. Replace self-signed lab certs with Let's Encrypt ACME / AWS ACM (Phase 11).
4. Ship JSON access logs (`json_edge`) to Loki/ELK and scrape metrics into Prometheus/Grafana (Phase 14).

## 23. Final Deliverables

- Complete Nginx 1.30 config suite, `nftables` edge ruleset, WireGuard admin template, `systemd` drop-in, two Spring Boot 4.2.1 / Java 25 services, SAN cert generator, `net_diag.sh`, static security linter, mock backend simulator, and passing automated unittest suite under `projects/phase-02-nginx-reverse-proxy/`.

## 24. Interview Discussion

Highlight: (1) modern Nginx 1.30 `http2 on;` + HTTP/3 readiness, (2) preventing `TIME_WAIT` exhaustion via upstream `keepalive`, (3) defense against `X-Forwarded-*` spoofing paired with Spring Boot 4.2 `server.request.header.forwarded.strategy`, (4) why `proxy_buffering off;` matters for LLM SSE streaming, and (5) `nftables` + `127.0.0.1` defense-in-depth plus WireGuard for private admin endpoints.
