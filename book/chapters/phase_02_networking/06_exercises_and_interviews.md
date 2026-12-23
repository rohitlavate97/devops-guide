# Phase 02 (Part 6) — Practical Exercises and Interview Preparation

## 2.16 Hands-On Practical Exercises (Section H)

### Beginner Exercises
1. **CIDR Subnetting Drill:** Divide `10.50.0.0/20` into four equal subnets, list network address, broadcast address, first/last usable IP, and AWS usable IP count (subtract 5 reserved!). Verify using Python's `ipaddress` module.
2. **`curl` Latency Decomposition:** Run `curl -w` against three public HTTPS sites and record `dns`, `tcp`, `tls`, `ttfb`, and `total`. Run a second time against a warm host and observe keep-alive / cache impact.
3. **DNS Hierarchy Trace:** Run `dig +trace` on a public domain and annotate the exact Root → TLD → Authoritative NS delegation chain plus TTL values.
4. **OSI Incident Tagging:** Classify five real errors into OSI/TCP-IP layers: `NXDOMAIN`, `Connection refused`, `Connection timed out`, `SSL_ERROR_BAD_CERT_DOMAIN`, and `HTTP 504 Gateway Timeout`.

### Intermediate Exercises
5. **Deploy Project 02 Locally or on Ubuntu VM:** Run `mock_backends.py` (or both Maven Spring Boot services), configure Nginx with `generate_dev_certs.sh`, test load balancing across `order-01`/`order-02`, verify `/actuator/health` returns `403`, and confirm `/healthz` returns `200`.
6. **Header-Spoofing Proof:** Send forged `X-Forwarded-For` and `X-Forwarded-Proto: http` headers directly to backend port `8081` (observe spoof succeeds!) vs. through Nginx `443` (observe edge overwrites them!).
7. **`tcpdump` Loopback Inspection:** Capture traffic on `lo` port `8081` while issuing 5 `curl` requests through Nginx **with** vs. **without** `keepalive 32;`. Count `SYN` packets—prove how keep-alive eliminates connection churn!
8. **`nftables` Safe Lab Ruleset:** Load `firewall/nftables-edge.conf` inside a snapshot-backed disposable VM (after verifying SSH rule!). Run `nmap` / `nc -vz` from another VM against ports `22`, `80`, `443`, `8081`, and `8083` and verify only `22`, `80`, `443` respond.

### Advanced Exercises
9. **Enable HTTP/3 (QUIC) on Nginx:** Uncomment `listen 443 quic reuseport; http3 on;` + `Alt-Svc: h3=":443"; ma=86400`, open `UDP/443` in `nftables`, and confirm both TCP HTTP/2 and UDP HTTP/3 negotiate cleanly (note: check `nginx -V` includes `--with-http_v3_module`).
10. **Simulate Streaming SSE Through Nginx:** Add a tiny FastAPI or Python SSE endpoint emitting 1 chunk/sec for 10 seconds on `127.0.0.1:8000/api/v1/ai/stream`. Compare client receipt timings with `proxy_buffering on;` (stalls!) vs. `proxy_buffering off;` (real-time tokens!).
11. **WireGuard Two-Node Private Admin Mesh:** Pair two lab VMs over WireGuard (`10.99.0.1/24` ↔ `10.99.0.2/24`), move SSH / `/actuator` access strictly to `iifname "wg0"`, verify zero public exposure, and measure latency with `ping` + `iperf3`.
12. **MTLS (Mutual TLS) Proof of Concept:** Create a lab CA, sign both server and client certs with SAN/EKU extensions, add `ssl_client_certificate` + `ssl_verify_client on;` on an internal `/admin` location, and verify unauthenticated clients fail handshake while valid client-cert requests succeed.

---

## 2.17 Interview Preparation (Section I)

### Fundamental Questions

**Q1. Walk through what happens from typing `https://api.nexusflow.example` in a browser until the JSON response renders.**  
*Answer:* (1) Browser checks local/OS DNS cache → `systemd-resolved` → recursive resolver → Root → TLD → Authoritative NS returns `A`/`AAAA` record (TTL). (2) Routing table (`ip route get`) selects egress interface; ARP/NDP resolves gateway MAC. (3) TCP 3-way handshake (`SYN`/`SYN-ACK`/`ACK`) on port `443` (or QUIC/UDP for HTTP/3). (4) **TLS 1.3 1-RTT handshake** sends SNI + ALPN (`h2`), verifies X.509 chain/SAN/expiry, derives symmetric AEAD keys. (5) Encrypted HTTP/2 `GET` reaches Nginx, which sanitizes headers, selects upstream (`least_conn`), forwards over pooled HTTP/1.1 keep-alive to Spring Boot, returns JSON response with security headers, and browser renders.

**Q2. What is the difference between `Connection refused` and `Connection timed out`?**  
*Answer:* `Connection refused` means packets reached the target OS and the kernel actively returned a **TCP `RST`**—no process is listening on that IP:port (or firewall uses `REJECT`). `Connection timed out` means packets vanished with **zero reply**—almost always a stateful firewall, Security Group, NACL, or blackhole route silently dropping traffic.

**Q3. How many usable IPs exist in a `/24` vs `/20` subnet on standard Linux vs. inside an AWS VPC?**  
*Answer:* A `/24` has `2^8 = 256` addresses (`254` usable normally, **`251` usable in AWS** because AWS reserves `.0`, `.1` router, `.2` DNS, `.3` future, `.255` broadcast). A `/20` has `2^12 = 4,096` addresses (`4,094` usable normally, **`4,091` in AWS**—great for EKS VPC CNI pod density!).

### Intermediate Questions

**Q4. Why is HTTP/3 (QUIC) faster than HTTP/2 on lossy mobile networks?**  
*Answer:* HTTP/2 eliminated *application-layer* head-of-line blocking by multiplexing streams, but all streams still share **one TCP connection**. If a single packet drops, the kernel holds *every* stream until retransmission arrives (**TCP HoL blocking**). HTTP/3 runs **QUIC over UDP** with independent encrypted streams and built-in TLS 1.3—losing a packet in stream A never stalls stream B, and connection IDs survive Wi-Fi→5G IP roaming!

**Q5. Why did Nginx deprecate `listen 443 ssl http2;`?**  
*Answer:* Starting with Nginx 1.25.1 (and standard in 1.30.x), HTTP/2 moved to a standalone directive (**`http2 on;`**) so HTTP/2 settings apply consistently across virtual servers instead of being coupled per-socket on the `listen` line (matching `http3 on;`).

**Q6. What is SNI, and why do multi-tenant HTTPS gateways fail without it?**  
*Answer:* *Server Name Indication* transmits the target hostname inside the plaintext TLS `ClientHello` **before** encryption starts. Without SNI, a server hosting 50 domains on one IP (`443`) cannot tell which TLS certificate to present, breaking verification.

**Q7. Explain `proxy_buffering off;` and why AI/LLM engineers care deeply about it.**  
*Answer:* Nginx buffers backend responses into memory/disk by default so fast backends finish quickly and free worker threads from slow mobile clients. However, for **Server-Sent Events (SSE)** or streaming LLM token output, buffering holds back tokens until the buffer fills or response finishes—making time-to-first-token (TTFT) feel frozen! Setting `proxy_buffering off; proxy_cache off; proxy_read_timeout 300s;` streams every token immediately.

### Advanced & Security Questions

**Q8. Why does a certificate work in Chrome/macOS yet fail with `PKIX path building failed` in Java or `CERTIFICATE_VERIFY_FAILED` in Python?**  
*Answer:* Almost always an **incomplete certificate chain** (server served only the leaf cert without intermediate CA cert(s), i.e., `cert.pem` instead of `fullchain.pem`). Browsers often fetch missing intermediates via AIA chasing or cache them; Java, Python, Go, and `curl` reject incomplete chains strictly! Also check SAN matching and host clock skew (`chrony`).

**Q9. Explain `X-Forwarded-*` spoofing and how Spring Boot 4.2 handles forwarded headers safely.**  
*Answer:* Clients can send arbitrary `X-Forwarded-For: 10.0.0.1` or `X-Forwarded-Proto: https` headers. If an app trusts them blindly, attackers spoof client IPs (bypassing rate limits/audit logs) or protocol checks. At the **public edge**, Nginx must **overwrite** `X-Forwarded-For`, `X-Real-IP`, `X-Forwarded-Proto`, `X-Forwarded-Host`, and clear RFC 7239 `Forwarded`. On **Spring Boot 4.2+**, configure `server.request.header.forwarded.strategy: web-server` (or `framework` when `X-Forwarded-Prefix` rewriting is needed)—never mix it with deprecated `server.forward-headers-strategy`—and restrict backend access strictly to the trusted proxy!

**Q10. Why does `TIME_WAIT` accumulate on reverse proxies under load, and how do you eliminate it?**  
*Answer:* The side that initiates TCP `FIN` holds `TIME_WAIT` for `2×MSL` (~60s on Linux) to prevent stale packets from corrupting recycled 5-tuples. Without pooling, Nginx opens and closes a fresh ephemeral port to Spring Boot on every HTTP request, exhausting `32768–60999` (~28k ports) at ~450–500 req/s! Enabling **`upstream { keepalive 32; }`** + **`proxy_http_version 1.1;`** + **`proxy_set_header Connection "";`** reuses persistent backend sockets and cuts `TIME_WAIT` near zero.

**Q11. Why must you NEVER block all ICMPv6 traffic in `nftables` or Security Groups?**  
*Answer:* IPv6 relies on **ICMPv6** for **Neighbor Discovery Protocol (NDP)** (replacing ARP) and **Path MTU Discovery** (*Packet Too Big* messages). Dropping all ICMPv6 breaks basic neighbor resolution and silently stalls large TLS/data transfers (PMTU blackholes!).

### Scenario-Based & Troubleshooting Questions

**Q12. Scenario: Users suddenly report `502 Bad Gateway` on `/api/v1/orders`, while `/healthz` returns `200 OK` and `curl http://127.0.0.1:8081/api/v1/orders` works locally on RHEL.**  
*Answer:* Because `/healthz` is served locally by Nginx and direct loopback `curl` succeeds, the JVM is healthy—so the block sits **between Nginx and loopback**. On **RHEL 9/10**, suspect **SELinux** blocking Nginx outbound connects (`getsebool httpd_can_network_connect` → `off`, confirmed via `ausearch -m avc -ts recent` and fixed with `sudo setsebool -P httpd_can_network_connect 1`)! Also check Nginx `error.log` for exact error (`Permission denied` vs `Connection refused`).

**Q13. Scenario: Large PDF uploads for a RAG ingestion API return `413 Payload Too Large` immediately, without ever hitting FastAPI logs.**  
*Answer:* Nginx defaults to **`client_max_body_size 1m;`**. Raise `client_max_body_size` deliberately *only* on the upload location (e.g., `25m;`), increase `client_body_timeout`, and consider **presigned S3 direct uploads** (Phase 11/19) so multi-hundred-MB files never tie up edge proxy workers!

**Q14. Scenario: `curl` to an external API takes 5.2 seconds consistently inside Kubernetes, while `curl` with a trailing dot (`api.example.com.`) takes 180 ms.**  
*Answer:* Classic **`ndots:5`** DNS search-domain amplification! With fewer than 5 dots, glibc tries appending every search domain in `/etc/resolv.conf` before resolving the absolute name; if one search-domain lookup times out (~5s UDP retry), every call stalls. Fix by tuning `dnsConfig.options: [{name: ndots, value: "2"}]`, fixing slow CoreDNS upstream, or using FQDN trailing dots where appropriate.

### Architecture Design Question

**Q15. Design the network architecture for a multi-tenant SaaS + AI platform serving global browsers, Spring Boot microservices, PostgreSQL, Kafka, and GPU-hosted LLM streaming endpoints.**  
*Answer:* (1) **Addressing:** Non-overlapping RFC 1918 VPC CIDR (`10.20.0.0/16`) split into public edge `/24`s, large `/20` private app/EKS subnets (for pod IP headroom), `/24` data subnets, and `/22` GPU subnets, dual-stack IPv6 ready. (2) **Edge:** Global CDN/WAF + TLS 1.3 + HTTP/2 (HTTP/3 optional) terminating at L7 ALB/Envoy gateway, enforcing rate limits (req/s on REST, **tokens/min** on LLM routes!), anti-spoofing headers, and separate **unbuffered SSE route** (`proxy_buffering off;`, longer read timeouts). (3) **East-West & Security:** Default-deny Security Groups + `nftables` / K8s NetworkPolicies, private VPC endpoints (avoiding NAT GW data fees!), **mTLS** inside the cluster, zero public `/actuator` or DB ports, **WireGuard / AWS SSM** for admin ops, and structured JSON edge logs (`$request_time` vs `$upstream_response_time`) shipped to Loki/ELK with correlation IDs.
