# Phase 02 (Part 3) — Firewalls, Reverse Proxies, Load Balancing, VPNs, and Diagnostics

## 2.9 Firewalls: `nftables` and `ufw` (Topic 14)

### A. Modern Linux Packet Filtering Architecture

> **Legacy vs. Modern Shift — `nftables` Replaces `iptables`:**  
> Ubuntu 24.04/26.04, Debian 13, and RHEL 9/10 run **`nftables`** inside the kernel Netfilter framework (replacing legacy `iptables`, `ip6tables`, `arptables`, and `ebtables` with one unified atomic API). `ufw` (Uncomplicated Firewall) on Ubuntu is a friendly frontend that writes `nftables` rules underneath (via `iptables-nft`).

```mermaid
flowchart LR
    NIC["NIC Ingress"] --> PREROUTE["prerouting (DNAT)"]
    PREROUTE --> ROUTE{"Routing Decision"}
    ROUTE -- "For this host" --> INPUT["input hook (policy drop!)"]
    INPUT --> APP["Socket: Nginx :443 / SSH :22"]
    ROUTE -- "Pass-through (VPN/Docker)" --> FWD["forward hook"]
    APP --> OUTPUT["output hook"]
    OUTPUT --> POSTROUTE["postrouting (SNAT/Masquerade)"]
    FWD --> POSTROUTE
    POSTROUTE --> NICOUT["NIC Egress"]
```

**Production Principle — Defense in Depth:**
1. **Default-deny inbound (`policy drop`)**; accept loopback (`iif lo`) and **`ct state established,related`** first!
2. **Never expose Spring Boot (`8081/8082`), PostgreSQL (`5432`), Redis (`6379`), or `/actuator` directly** to the public interface—bind apps to `127.0.0.1` (same host) *and* drop direct ports in `nftables`/Cloud Security Groups.
3. **Open both TCP/443 and UDP/443** if enabling HTTP/3 (QUIC).
4. **Prevent SSH Lockout:** Always allow SSH (`tcp dport 22`) *before* activating `policy drop`, and use `nft -c -f /etc/nftables.conf` syntax-check first!

```bash
# Ubuntu UFW quick baseline (good for single-host startups)
sudo ufw default deny incoming
sudo ufw default allow outgoing
sudo ufw allow OpenSSH
sudo ufw allow 80/tcp
sudo ufw allow 443/tcp
sudo ufw status verbose

# Direct nftables atomic inspection & syntax validation (preferred for IaC/enterprises!)
sudo nft list ruleset
sudo nft -c -f /etc/nftables.conf
```

---

## 2.10 Reverse Proxies and Load Balancing (Topics 15–16)

### A. Forward Proxy vs. Reverse Proxy

- **Forward Proxy** sits in front of **clients** (outbound control, corporate filtering, egress allow-listing).
- **Reverse Proxy** sits in front of **servers** (TLS termination, routing, buffering, rate limiting, header sanitization, hiding backend topology, zero-downtime blue/green swaps).

### B. Load Balancing Algorithms & Health Checks

| Algorithm | How It Works | Best For | Pitfall |
| :--- | :--- | :--- | :--- |
| **Round Robin** | Cycles sequentially (supports `weight=`) | Homogeneous stateless REST APIs | Can overload a slow node hit by heavy queries |
| **Least Connections** (`least_conn`) | Sends to backend with fewest active requests | Variable latency APIs, **LLM/RAG inference**, mixed queries | Slight state bookkeeping |
| **IP Hash** (`ip_hash`) | Hashes client IP to sticky backend | Legacy stateful sessions | Uneven skew behind corporate NAT / mobile carriers |
| **Consistent Hash** (`hash $key consistent`) | Minimal remapping when nodes join/leave | Caching layers, prompt-prefix/KV-cache locality in LLMs! | Requires good key cardinality |

- **Passive health checks** (Nginx OSS): `max_fails=3 fail_timeout=30s` marks a backend down after 3 errors. *(Active probing requires Nginx Plus, HAProxy, Envoy, or Kubernetes readiness probes in Phase 12.)*
- **L4 vs. L7 Load Balancing:**
  - **L4 (TCP/UDP — NLB, HAProxy TCP, IPVS):** forwards raw packets without terminating TLS; ultra-low latency, massive throughput.
  - **L7 (HTTP/gRPC — Nginx, ALB, Envoy, Traefik):** inspects URLs, headers, cookies, terminates TLS, routes `/api/v1/orders` vs `/api/v1/ai/chat`, applies rate limits.

> **AI / LLM Streaming Gotcha (SSE & Token Streaming):**  
> Default Nginx **`proxy_buffering on;`** buffers upstream responses until a chunk fills—**freezing ChatGPT-style token streaming** so users see nothing for 10 seconds and then everything at once! On Server-Sent Events (`text/event-stream`) or streaming LLM routes, explicitly configure:
> `proxy_buffering off; proxy_cache off; proxy_read_timeout 300s; proxy_set_header Connection "";`

---

## 2.11 VPNs: WireGuard, OpenVPN, and IPsec (Topic 17)

A **VPN** encapsulates encrypted packets inside an outer IP/UDP tunnel so private admin surfaces (SSH, `/actuator`, PostgreSQL, Kubernetes API) stay completely off the public Internet.

| Dimension | **WireGuard** | **OpenVPN** | **IPsec (IKEv2)** |
| :--- | :--- | :--- | :--- |
| **Implementation** | **In-kernel Linux** (~4k lines of code!) | User-space daemon (TLS/OpenSSL) | Kernel + daemon (`strongSwan`) |
| **Crypto** | Modern fixed suite (Noise, Curve25519, ChaCha20-Poly1305) | Configurable TLS 1.3 / X.509 | Configurable (IKEv2/AES-GCM) |
| **Throughput & Latency** | **Fastest** (zero-copy kernel path, fast roaming!) | Moderate | High (hardware offload) |
| **Port / Firewall** | **UDP** (`51820`) — easily blocked by strict corporate Wi-Fi | UDP or **TCP/443** fallback | UDP 500/4500 (NAT traversal) |
| **Enterprise Fit** | DevOps admin VPNs, mesh overlays (Tailscale/Netbird) | Legacy corporate TCP/443 fallback | Site-to-site router/AWS VPC tunnels |

---

## 2.12 Network Troubleshooting & Essential CLI Toolkit (Topics 18–20)

### B. Layered Network Triage Flowchart

```mermaid
flowchart TD
    ERR["Network Failure: App Unreachable / Slow / 502 / 504"] --> DNS["L7 DNS: dig +short host & resolvectl"]
    DNS -- "NXDOMAIN / Wrong IP" --> FIXDNS["Fix DNS record, TTL, search domain, or /etc/hosts"]
    DNS -- "IP Correct" --> REACH["L3 Route/ICMP: ip route get IP & ping / mtr -rn"]
    REACH -- "100% loss" --> FIXL3["Note: ICMP may be blocked! Check TCP next; check SG/NACL/route table"]
    REACH -- "OK or ICMP blocked" --> PORT["L4 Socket: ss -tlnp (server) & curl -v / nc -vz IP PORT (client)"]
    PORT -- "Connection refused" --> FIXPROC["Nothing listening on that IP:port (bound to 127.0.0.1 vs 0.0.0.0?)"]
    PORT -- "Timeout" --> FIXFW["Firewall/SG/NACL silent drop or asymmetric routing! Check nft list ruleset"]
    PORT -- "Connected" --> TLS["L6 TLS: openssl s_client -servername HOST (chain, SAN, expiry)"]
    TLS -- "Cert/Chain error" --> FIXTLS["Install fullchain.pem, fix SAN/clock skew (chrony)"]
    TLS -- "TLS OK" --> HTTP["L7 HTTP: curl -svo /dev/null -w timing breakdown"]
    HTTP -- "Still mystery" --> PCAP["Capture wire truth: sudo tcpdump -ni any port 443 -w cap.pcap -> Wireshark"]
```

### C. High-Signal CLI Commands (Topics 19–20)

#### 1. `curl` Timing Breakdown (pinpoints DNS vs. TCP vs. TLS vs. slow backend TTFB!)
```bash
curl -sS -o /dev/null -w \
  "code=%{http_code} dns=%{time_namelookup}s tcp=%{time_connect}s tls=%{time_appconnect}s ttfb=%{time_starttransfer}s total=%{time_total}s\n" \
  https://api.nexusflow.example/healthz

# Test a new Nginx vhost BEFORE DNS points to it (preserves SNI + Host header!):
curl -vk --resolve api.nexusflow.example:443:127.0.0.1 https://api.nexusflow.example/api/v1/orders
```

#### 2. `dig` DNS Investigation
```bash
dig +short api.nexusflow.example A
dig +trace api.nexusflow.example A              # Full root -> TLD -> auth delegation chain
dig @1.1.1.1 api.nexusflow.example +noall +answer +ttlid
```

#### 3. `ping`, `traceroute`, and `mtr`
```bash
ping -c 4 1.1.1.1
traceroute -n -T -p 443 api.nexusflow.example   # TCP traceroute works when ICMP is filtered!
mtr -rn -c 20 203.0.113.20                      # Combined ping + traceroute packet-loss stats
```

#### 4. `tcpdump` & Wireshark Analysis (Topic 20)
```bash
# Capture SYN/RST/FIN flags live on port 8081 (no DNS resolution -n, no truncation -s0)
sudo tcpdump -ni lo 'tcp port 8081 and (tcp[tcpflags] & (tcp-syn|tcp-rst|tcp-fin) != 0)'

# Capture HTTP/TLS traffic to a .pcap file for Wireshark GUI inspection
sudo tcpdump -ni eth0 host 203.0.113.10 and port 443 -s0 -c 500 -w /tmp/edge_443.pcap

# Quick Wireshark display filters (GUI or tshark CLI):
#   tcp.analysis.retransmission        -> Packet loss / congestion
#   tcp.flags.reset == 1               -> Service crash / refused / firewall RST
#   tls.handshake.type == 1            -> ClientHello (inspect SNI & ciphers)
#   http.response.code >= 500          -> Backend 5xx failures (unencrypted legs)
```

> **Security Warning:** Packet captures (`.pcap`) on unencrypted internal legs (`127.0.0.1:8081`) capture **full request headers, cookies, JWTs, and PII** in plaintext! Restrict captures with `umask 0077`, limit packet count (`-c`), and delete `.pcap` files immediately after triage.
