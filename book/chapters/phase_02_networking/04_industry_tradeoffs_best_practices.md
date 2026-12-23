# Phase 02 (Part 4) — Industry Application, Trade-Offs, and Production Best Practices

## 2.13 Industry-Level Application (Section D)

| Organization / Workload | Networking Architecture | Primary Edge Pattern |
| :--- | :--- | :--- |
| **Startups** | Single VPC/VM, UFW/Security Groups, Let's Encrypt auto-TLS | Nginx / Caddy reverse proxy on 1–2 hosts fronting monolith/Spring Boot |
| **B2B SaaS** | Multi-AZ VPC, private subnets for app/DB, NAT GW, CDN | AWS ALB / Cloudflare edge → Ingress/Nginx → microservices |
| **FinTech / Regulated** | Strict egress allow-lists, private VPC links, **mTLS**, WAF, IPsec site-to-site | Dedicated HAProxy/Envoy/Nginx + zero-trust internal identity + full packet/flow logs |
| **Product Engineering** | Dual-stack IPv4/IPv6 edge, HTTP/2 & HTTP/3 QUIC, regional CDNs | Managed L7 CDN + regional L7 LB + gRPC internal east-west |
| **Cloud-Native / K8s** | Overlay/VPC CNI (1 IP per pod!), NetworkPolicies, Gateway API | Envoy/Nginx Gateway API controller (graduating from Ingress in Phase 12!) |
| **AI / LLM & RAG** | Long-lived **SSE streaming** (`proxy_buffering off`), large uploads (PDFs/images), high egress throughput | Dedicated AI API gateway (rate limit by **tokens/min**, not just req/s — Phase 18!) + prefix-aware routing for KV-cache reuse |

---

## 2.14 Comprehensive Trade-Off Analyses (Section E)

### E.1 Reverse Proxy / Edge Selection: Nginx vs. HAProxy vs. Envoy vs. Caddy

| Criterion | **NGINX 1.30 (OSS)** | **HAProxy** | **Envoy Proxy** | **Caddy** |
| :--- | :--- | :--- | :--- | :--- |
| **Static files & general HTTP** | **Best-in-class** | Not designed for static files | Moderate | Very good |
| **Active health checks / L4 LB** | Passive only (active is Plus!) | **Best-in-class** | **Best-in-class** | Basic |
| **Dynamic xDS / K8s / gRPC** | Reload-based | Runtime API + reload | **Native xDS / zero-reload** | Admin JSON API |
| **Auto TLS (ACME)** | Needs `certbot` | External/lua | External (cert-manager) | **Built-in automatic!** |
| **Ops complexity** | **Low** (ubiquitous!) | Medium | High (built for control planes!) | **Very low** |

**Decision Rule:** Choose **Nginx 1.30** for rock-solid VMs, static assets, and multi-Spring-Boot reverse proxying (Phase 02). Choose **HAProxy** for ultra-high-throughput L4/L7 TCP+active-check clusters. Choose **Envoy** behind Kubernetes Gateway API / Istio / modern AI gateways (Phases 12 & 18). Choose **Caddy** for rapid small-team deployments wanting zero-config HTTPS.

### E.2 Edge TLS Termination vs. End-to-End TLS / mTLS

- **TLS Termination at Proxy (HTTP to `127.0.0.1`):** Lowest CPU/cert overhead, enables L7 caching/inspection/WAF. Safe **only** on localhost or strictly isolated private networks.
- **End-to-End TLS (Re-encryption) / mTLS:** Mandatory for FinTech, PCI-DSS, HIPAA, and zero-trust multi-host clusters where east-west sniffing is a threat. Higher certificate lifecycle complexity (solved by cert-manager/service mesh in Phases 12 & 15).

### E.3 Firewalling: `nftables` vs. `ufw` vs. Cloud Security Groups

- **`ufw`:** fastest human syntax for single Ubuntu nodes; limited expressive power for complex NAT/Docker/Kubernetes interactions.
- **`nftables`:** atomic ruleset reloads (`nft -f`), native sets/maps, IPv4+IPv6 unified `inet` tables, zero legacy bloat—best for IaC and Ansible fleets (Phase 05).
- **Cloud Security Groups (Phase 11):** stateful virtual firewalls outside the VM OS (even a misconfigured host won't drop packets prematurely or accidentally leak ports). **Best practice:** pair Cloud SGs (outer perimeter) **with** host `nftables` / `127.0.0.1` bindings (inner defense-in-depth)!

### E.4 HTTP/2 vs. HTTP/3 (QUIC)

- Enable **HTTP/2** (`http2 on;`) unconditionally over TLS 1.3—universal client support, dramatic multiplexing gains.
- Add **HTTP/3 (QUIC)** for mobile/high-loss public web users—**but verify UDP/443 firewall rules, cloud LB support, and fallback TCP/443** (some corporate networks still block UDP/443!).

---

## 2.15 Production Best Practices Checklist (Section G)

### Security
- [ ] **TLS 1.3 + TLS 1.2 only** (modern AEAD ciphers); disable TLS 1.0/1.1, `server_tokens off;`, weak DH params.
- [ ] **Anti-spoofing:** Overwrite `X-Forwarded-Proto`, `X-Forwarded-Host`, `X-Forwarded-Port`, and `X-Real-IP` at the public edge—never blindly trust client-supplied values!
- [ ] **Spring Boot 4.2+:** Set `server.request.header.forwarded.strategy: web-server` (or `framework` if rewriting path prefixes via `X-Forwarded-Prefix`), **and restrict exposure** to trusted proxy peers only.
- [ ] **Block internal endpoints publicly:** Explicitly `deny all;` on `/actuator` (except maybe `/actuator/health/readiness` if needed behind ACL) and `/metrics` at the Nginx edge.
- [ ] **Bind internal backends to `127.0.0.1`** (or private VLAN) and verify via `ss -tlnp` + `nftables`.
- [ ] **Automate certificate renewal** (`certbot renew --dry-run` via `systemd` timer) + alert **< 21 days before expiry**.
- [ ] Set HSTS (`Strict-Transport-Security`), `X-Content-Type-Options: nosniff`, `Referrer-Policy`, and `client_max_body_size` deliberately per route.

### Performance, Reliability & Cost
- [ ] Always enable **`proxy_http_version 1.1;`** + **`proxy_set_header Connection "";`** + **`keepalive 32;`** inside `upstream` blocks to eliminate `TIME_WAIT` port exhaustion!
- [ ] Explicitly tune `proxy_connect_timeout` (fast, e.g., `3s–5s`), `proxy_send_timeout`, and `proxy_read_timeout` (short for REST `15s–30s`, long `300s` + `proxy_buffering off;` for SSE/AI streaming!).
- [ ] **Do NOT retry non-idempotent `POST` requests** blindly (`proxy_next_upstream` safe only for `GET`/`HEAD`/idempotent endpoints).
- [ ] Emit **JSON access logs** including `$request_time` (total client time) AND `$upstream_response_time` (backend time) — instantly separates slow network clients from slow Spring Boot/DB/LLM code!
- [ ] **Test before reload:** Always run **`sudo nginx -t && sudo systemctl reload nginx`** (graceful zero-downtime worker reload—never `restart` in production!).
- [ ] Enable `gzip` / Brotli for JSON/JS/CSS (never compress already-compressed images/PDFs or sensitive reflected payloads—BREACH risk on CSRF tokens!).
- [ ] Track NAT Gateway data-processing fees and cross-AZ traffic costs in cloud deployments (Phase 11 FinOps — e.g., use VPC Endpoints for S3/ECR!).
