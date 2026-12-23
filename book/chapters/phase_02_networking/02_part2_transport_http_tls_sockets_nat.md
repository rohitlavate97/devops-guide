# Phase 02 (Part 2) — TCP/UDP, HTTP/1.1–3, TLS 1.3, Sockets, and NAT

## 2.5 TCP vs. UDP (Topic 9)

### A. Fundamentals & Comparison

| Feature | **TCP** (Transmission Control Protocol) | **UDP** (User Datagram Protocol) |
| :--- | :--- | :--- |
| **Connection** | Stateful (3-way handshake + teardown) | Connectionless (fire-and-forget datagrams) |
| **Reliability & Order** | Retransmissions, ACKs, strict byte-stream ordering | No delivery or order guarantee (app handles it) |
| **Overhead / Latency** | 20-byte header + handshake RTT + head-of-line blocking | 8-byte header, 0-RTT connection setup |
| **Flow / Congestion Control** | Sliding window, CUBIC (default) or **BBR** | None at L4 (QUIC adds its own in L4.5!) |
| **Production Uses** | HTTP/1.1, HTTP/2, PostgreSQL, Redis, Kafka, gRPC, SSH | DNS queries, NTP/Chrony, WireGuard VPN, WebRTC, **HTTP/3 (QUIC)** |

### B. TCP Three-Way Handshake & Teardown

```mermaid
sequenceDiagram
    participant C as "Client (curl / Browser)"
    participant S as "Server (Nginx :443)"

    Note over C,S: Connection Setup (1 RTT)
    C->>S: SYN (seq=100, MSS=1460)
    S-->>C: SYN-ACK (seq=500, ack=101)
    C->>S: ACK (seq=101, ack=501)
    Note over C,S: ESTABLISHED — Bidirectional byte stream

    Note over C,S: Graceful Close
    C->>S: FIN
    S-->>C: ACK
    S-->>C: FIN
    C->>S: ACK (client enters TIME_WAIT for 2*MSL ~60s on Linux)
```

> **Production Gotcha — `TIME_WAIT` Exhaustion & `TCP RST`:**
> - **Active closer holds `TIME_WAIT`** (preventing delayed duplicate packets from corrupting a recycled 4-tuple). If a proxy opens *new* backend TCP connections for every HTTP request instead of using **HTTP keep-alive connection pooling**, ephemeral ports (`32768–60999` ≈ 28k ports) exhaust under ~500 req/s! **Always configure `keepalive` in Nginx `upstream` blocks!**
> - **`Connection refused` (`RST`)** = packet reached host OS, **nothing listening** on that port (or actively rejected).
> - **`Connection timed out`** = packet **silently dropped** (firewall/Security Group/NACL/blackhole route).

---

## 2.6 HTTP, HTTPS, HTTP/2, and HTTP/3 (Topic 10)

### A. Protocol Evolution

| Generation | Transport | Multiplexing | Head-of-Line (HoL) Blocking | Key Nginx 1.30 Directive |
| :--- | :--- | :--- | :--- | :--- |
| **HTTP/1.1** | TCP | No (1 req/conn unless pipelined — rarely used) | Yes (browser opens 6 TCP conns/origin) | Default (`proxy_http_version 1.1;`) |
| **HTTP/2** | TCP + TLS | Yes (binary frames, streams on 1 TCP conn) | L7 solved; **L4 TCP packet loss still stalls all streams** | **`http2 on;`** *(replaces deprecated `listen ... http2;`)* |
| **HTTP/3** | **QUIC (UDP 443) + TLS 1.3** | Yes (independent encrypted streams) | **Eliminated** (loss on 1 stream never blocks others!) | `listen 443 quic reuseport; http3 on;` |

**High-Signal HTTP Status Codes for DevOps & Microservices:**
- `2xx`: `200 OK`, `201 Created`, `204 No Content`
- `3xx`: `301 Moved Permanently` (cached aggressively!), `302/307 Found/Temp Redirect` (`307` preserves POST method!), `304 Not Modified`
- `4xx` *(client/edge)*: `400 Bad Request`, `401 Unauthorized` (missing/bad auth), `403 Forbidden` (authenticated, denied!), `404 Not Found`, `413 Payload Too Large` (Nginx default `client_max_body_size 1m` breaks file/RAG PDF uploads!), `429 Too Many Requests` (rate limit)
- `5xx` *(server/proxy)*: `500 Internal Server Error`, **`502 Bad Gateway`** (Nginx couldn't connect to upstream or invalid response), `503 Service Unavailable` (maintenance/overloaded), **`504 Gateway Timeout`** (upstream exceeded `proxy_read_timeout` — **classic LLM/RAG slow-response error!**)

**Safe vs. Idempotent Methods (Critical for Nginx Retries & Microservices!):**  
`GET`, `HEAD`, `OPTIONS` are safe & idempotent (safe to retry). `PUT` & `DELETE` are idempotent. **`POST` is NOT idempotent** — never blindly retry timed-out `POST /orders` inside Nginx (`proxy_next_upstream`), or you will double-charge customers unless you implement an idempotency key!

---

## 2.7 TLS/SSL and Public Key Infrastructure (Topic 11)

### A. TLS 1.3 Handshake (OpenSSL 3.5 LTS Baseline)

Modern HTTPS uses **TLS 1.3** (RFC 8446); SSLv2/v3, TLS 1.0, and TLS 1.1 are **obsolete and disabled**. TLS 1.3 cuts handshake latency from 2-RTT (TLS 1.2) to **1-RTT**, mandates Perfect Forward Secrecy (ephemeral ECDHE), and drops weak ciphers (RC4, CBC, SHA-1, static RSA).

```mermaid
sequenceDiagram
    participant C as "Client"
    participant S as "Nginx 1.30 (OpenSSL 3.5 LTS)"

    C->>S: ClientHello (TLS 1.3, ciphers, SNI="api.nexusflow.example", ALPN=["h2","http/1.1"], key_share)
    S-->>C: ServerHello (selected cipher AES_256_GCM / CHACHA20, server key_share)
    Note over C,S: Handshake traffic now encrypted!
    S-->>C: EncryptedExtensions + X.509 Certificate Chain + CertificateVerify + Finished
    C->>C: Verify SAN matches hostname, expiry, CA trust chain, signature
    C-->>S: Finished + Encrypted HTTP/2 Request (1-RTT complete!)
```

**Core Concepts Every Engineer Must Know:**
- **SNI (Server Name Indication):** Sends the hostname in `ClientHello` so one IP (`443`) can host dozens of distinct TLS certificates.
- **SAN (Subject Alternative Name):** Modern browsers/Java/Python check **SAN**, *never* legacy `CN` (Common Name). Self-signed certs without SAN fail verification!
- **ALPN:** Negotiates `h2` vs `http/1.1` inside the TLS handshake (zero extra round-trip).
- **Certificate Chain:** Leaf cert → Intermediate CA cert(s) (`fullchain.pem`) → Root CA in OS trust store (`/etc/ssl/certs/ca-certificates.crt`). Missing intermediate certs cause `curl` to succeed on Mac/Windows browsers (which cache intermediates) while **crashing Java/Python/Linux clients**!
- **mTLS (Mutual TLS):** Both server *and* client present certificates—standard in FinTech service-to-service traffic and Kubernetes service meshes (Phases 12 & 15).
- **Automated Rotation:** Use **ACME / Let's Encrypt** (`certbot` or cloud ACM in Phase 11) for 90-day certs (and prepare for shorter industry lifetimes!). Expired certs remain one of the most preventable Sev-1 outages.

```bash
# Inspect live server TLS version, cipher, chain, SANs, and expiry date
echo | openssl s_client -connect api.nexusflow.example:443 -servername api.nexusflow.example 2>/dev/null \
  | openssl x509 -noout -subject -issuer -dates -ext subjectAltName
```

---

## 2.8 Ports, Sockets, `epoll`, and NAT (Topics 12–13)

### A. Ports & Socket Tuples

A TCP connection is uniquely identified by a **5-tuple**: `(protocol, src_ip, src_port, dst_ip, dst_port)`.
- **Well-known ports (`0–1023`):** Require `root` or `CAP_NET_BIND_SERVICE` (`22` SSH, `53` DNS, `80` HTTP, `443` HTTPS).
- **Registered ports (`1024–49151`):** Apps & DBs (`5432` PostgreSQL, `6379` Redis, `8080` Spring Boot, `8000` FastAPI/vLLM, `9092` Kafka).
- **Ephemeral ports (`32768–60999` Linux default):** Source ports assigned automatically for outbound connections (`cat /proc/sys/net/ipv4/ip_local_port_range`).
- **Unix Domain Sockets (`unix:/run/app.sock`):** Bypass TCP/IP loopback framing entirely—lower latency and file-permission access control for same-host proxies.

### B. Linux Socket Architecture & High Concurrency (`epoll`)

Nginx serves tens of thousands of concurrent connections using a small pool of event-driven worker processes (`worker_processes auto;`) powered by Linux **`epoll`** (O(1) readiness notification) instead of spawning one OS thread per connection. When accepting traffic, tune/understand:
- `net.core.somaxconn`: kernel listen queue ceiling (default `4096` on modern kernels).
- `ulimit -n` / `worker_rlimit_nofile`: every proxied connection consumes **2 file descriptors** (client socket + upstream socket!).

### C. NAT — Network Address Translation (Topic 13)

NAT rewrites IP headers (and usually ports) inside the Linux kernel connection-tracking table (**`conntrack`**):

| NAT Type | Rewrites | Classic DevOps / Cloud Example |
| :--- | :--- | :--- |
| **SNAT / Masquerade** | **Source IP/port** of outbound traffic | Private EC2/EKS nodes reaching the Internet via an **AWS NAT Gateway** (Phase 11); outbound Docker bridge traffic |
| **DNAT (Port Forwarding)** | **Destination IP/port** of inbound traffic | Load balancer or `docker run -p 8080:8080` forwarding host port into container namespace; Kubernetes `Service` ClusterIP routing (`kube-proxy`) |
| **PAT** | Many private IPs → 1 public IP via unique source ports | Office Wi-Fi & NAT Gateways (~64k ports per destination IP — high-QPS API callers can hit NAT port exhaustion!) |

```bash
# Inspect active sockets, TCP state distribution, and ephemeral port range
ss -s
ss -tlnp
cat /proc/sys/net/ipv4/ip_local_port_range
sysctl net.core.somaxconn net.ipv4.tcp_congestion_control
```
