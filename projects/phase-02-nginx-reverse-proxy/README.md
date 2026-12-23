# NexusFlow Edge Gateway — Phase 02 Project

Hardened **NGINX 1.30.x** reverse proxy & load balancer fronting **Spring Boot 4.2.x (Java 25)** microservices (`order-service` ×2 replicas + `catalog-service`) plus an SSE-ready streaming stub for future AI services (Phases 17–18).

## Key Highlights
- Modern **`http2 on;`** directive (replacing deprecated `listen 443 ssl http2;`) + optional HTTP/3 QUIC block.
- **TLS 1.3 + TLS 1.2** baseline (OpenSSL 3.5 LTS), ECDSA P-256 SAN dev cert generator.
- **Anti-spoofing forwarded headers** overwriting `X-Forwarded-*` and clearing RFC 7239 `Forwarded`, paired with **Spring Boot 4.2 `server.request.header.forwarded.strategy: web-server`**.
- **Public `/actuator` & `/metrics` denied**; internal ports bound strictly to `127.0.0.1` + dropped by `nftables`.
- **Upstream `keepalive`** + `least_conn` preventing `TIME_WAIT` ephemeral-port exhaustion.
- **SSE streaming readiness** (`proxy_buffering off; proxy_read_timeout 300s;`).

## Quick Offline Verification
```bash
python scripts/test_nginx_config.py
python -m unittest discover -s tests -v
```
