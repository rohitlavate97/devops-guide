# Phase 02 — Computer Networking for Software and AI Engineers

> **Verified Phase 02 Baseline (December 2026):**  
> **OS & Firewall:** Ubuntu 26.04 LTS (`nftables` default, `systemd-resolved`, `iproute2`, WireGuard kernel module)  
> **Edge & TLS:** **NGINX 1.30.x** stable (`1.30.9`; `1.28.x` EOL Apr 2026 — using modern `http2 on;` directive!), **OpenSSL 3.5 LTS** (TLS 1.3)  
> **Application Backends:** **Java 25 LTS / Spring Boot 4.2.x** (`server.request.header.forwarded.strategy: web-server | framework`)  
> **Phase Project:** `projects/phase-02-nginx-reverse-proxy/` — *NexusFlow Edge Gateway: Hardened Nginx Reverse Proxy & Load Balancer*

---

## 2.1 OSI Model and TCP/IP Model (Topics 1–2)

### A. Fundamentals

Every API call from a React browser to a Spring Boot microservice, every database query to PostgreSQL, and every streaming token returned by a vLLM server traverses a **layered protocol stack**. Layering lets each layer evolve independently (for example, swapping copper Ethernet for Wi-Fi or AWS ENI without rewriting HTTP or Spring Boot).

- **OSI Model (7 layers):** Conceptual troubleshooting reference separating physical transmission from application semantics.
- **TCP/IP Model (4 layers):** The practical implementation actually running inside the Linux kernel network stack and the Internet.

### B. Layered Mapping & Encapsulation Architecture

```mermaid
flowchart TB
    subgraph OSI["OSI 7-Layer Reference Model"]
        O7["L7 Application (HTTP/2, HTTP/3, DNS, gRPC, SSH)"]
        O6["L6 Presentation (TLS 1.3 Encryption, JSON/Protobuf)"]
        O5["L5 Session (TLS/HTTP2 Streams, Dialog Mgmt)"]
        O4["L4 Transport (TCP, UDP, QUIC — Ports)"]
        O3["L3 Network (IPv4, IPv6, ICMP — Routing)"]
        O2["L2 Data Link (Ethernet, Wi-Fi, ARP — MAC)"]
        O1["L1 Physical (Fiber, Copper, Radio — Bits)"]
        O7 --> O6 --> O5 --> O4 --> O3 --> O2 --> O1
    end

    subgraph TCPIP["TCP/IP 4-Layer Practical Model"]
        T4["Application (HTTP, DNS, TLS, SSH, gRPC)"]
        T3["Transport (TCP / UDP) -> Segment / Datagram"]
        T2["Internet (IPv4 / IPv6 / ICMP) -> Packet"]
        T1["Link / Network Access (Ethernet, ARP, NIC) -> Frame"]
        T4 --> T3 --> T2 --> T1
    end
```

**Encapsulation on the wire:** As your Spring Boot JSON payload descends the stack, each layer wraps the previous payload with its own **header** (and L2 adds a trailer checksum):

`[Ethernet Header | IPv4/IPv6 Header | TCP Header | TLS Record | HTTP/2 Payload | FCS]`

When a packet arrives at an AWS EC2 instance's virtual NIC, the Linux kernel peels headers off in reverse order (`L2 → L3 → L4 → socket buffer`) and wakes the waiting `nginx` or `java` process via `epoll_wait()`.

> **DevOps / SRE Mental Model:** Always tag incidents with a layer:
> - **L2/L3:** wrong VPC subnet route, missing Internet Gateway, SG/NACL IP block, MTU blackhole
> - **L4:** port closed (`Connection refused` = TCP RST), firewall silent drop (timeout), `TIME_WAIT` exhaustion
> - **L7:** HTTP `502 Bad Gateway` (upstream dead), `504 Gateway Timeout` (slow query/LLM inference), `404`/`401`, wrong `Host` header, CORS, expired TLS certificate

---

## 2.2 IPv4, IPv6, Subnetting, and CIDR (Topics 3–4)

### A. IPv4 vs. IPv6

| Property | **IPv4** | **IPv6** |
| :--- | :--- | :--- |
| **Address Width** | 32 bits (`4.3 billion` total; exhausted!) | 128 bits (`3.4 × 10³⁸`; eliminates NAT need) |
| **Notation** | Dotted quad: `10.20.1.15` | Colon hex: `2001:db8:abcd::1` (zero-compressed) |
| **Private / Docs Ranges** | RFC 1918: `10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`; Docs: `192.0.2.0/24`, `198.51.100.0/24`, `203.0.113.0/24` | ULA: `fc00::/7`; Link-local: `fe80::/10`; Docs: `2001:db8::/32` |
| **Loopback** | `127.0.0.1` (`127.0.0.0/8`) | `::1` |
| **Neighbor Discovery** | ARP (broadcast) | NDP over ICMPv6 (multicast) |

> **Cloud/Kubernetes Warning:** Never pick `172.17.0.0/16` (Docker default bridge) or overlapping RFC 1918 blocks for AWS VPCs you plan to peer or connect via VPN! Design non-overlapping ranges up front (e.g., `10.20.0.0/16` prod, `10.21.0.0/16` staging, `10.30.0.0/16` dev). Also remember: **blocking ALL ICMPv6 breaks IPv6 connectivity** (NDP + Path MTU Discovery!).

### B. CIDR (Classless Inter-Domain Routing) Cheat Sheet

CIDR notation `A.B.C.D/N` fixes the first **`N`** bits as the **network prefix** and leaves **`32 - N`** bits for **host addresses**. Total addresses = `2^(32-N)`.

| Prefix | Netmask | Total IPs | Usable (Standard Linux) | Usable (**AWS VPC Subnet***) | Typical Enterprise Use |
| :---: | :--- | ---: | ---: | ---: | :--- |
| `/32` | `255.255.255.255` | 1 | 1 | N/A | Single-host firewall rule, Elastic IP, loopback route |
| `/28` | `255.255.255.240` | 16 | 14 | 11 | Tiny dedicated endpoint/transit subnet |
| `/24` | `255.255.255.0` | 256 | 254 | 251 | Standard app/DB tier subnet, office LAN |
| `/22` | `255.255.252.0` | 1,024 | 1,022 | 1,019 | Medium Kubernetes worker-node subnet |
| `/20` | `255.255.240.0` | 4,096 | 4,094 | 4,091 | Large EKS pod-density subnet (VPC CNI allocates 1 IP/pod!) |
| `/16` | `255.255.0.0` | 65,536 | 65,534 | 65,531 | Entire AWS VPC or large cluster Pod CIDR |

*\*AWS reserves **5** IPs per subnet: `.0` network, `.1` VPC router, `.2` DNS, `.3` future use, and last address broadcast.*

**Worked Example — Splitting `10.20.0.0/16` for NexusFlow (Phase 11 VPC preview):**
- Public Edge Subnets (ALB / NAT GW): `10.20.0.0/24` (AZ-a), `10.20.1.0/24` (AZ-b)
- Private App / EKS Subnets: `10.20.16.0/20` (AZ-a: `10.20.16.0–10.20.31.255`), `10.20.32.0/20` (AZ-b: `10.20.32.0–10.20.47.255`)
- Private Data Subnets (RDS / Redis / MSK): `10.20.64.0/24` (AZ-a), `10.20.65.0/24` (AZ-b)
- Notice: zero overlap, clean room to add AZ-c or AI GPU subnets (`10.20.80.0/22`).

---

## 2.3 DNS — Domain Name System (Topic 5)

### A. Resolution Sequence Diagram

```mermaid
sequenceDiagram
    participant App as "Client / Browser / curl"
    participant Stub as "systemd-resolved (127.0.0.53)"
    participant Rec as "Recursive Resolver (VPC .2 / 1.1.1.1)"
    participant Root as "Root Nameserver (.)"
    participant TLD as "TLD Nameserver (.example / .com)"
    participant Auth as "Authoritative NS (Route 53 / Cloudflare)"

    App->>Stub: Query A api.nexusflow.example
    Stub->>Rec: Cache miss -> forward recursive query (UDP/53)
    Rec->>Root: Ask for api.nexusflow.example
    Root-->>Rec: Referral -> TLD NS for .example
    Rec->>TLD: Ask for api.nexusflow.example
    TLD-->>Rec: Referral -> Auth NS for nexusflow.example
    Rec->>Auth: Ask for api.nexusflow.example
    Auth-->>Rec: Answer: A 203.0.113.20 (TTL=300s)
    Rec-->>Stub: Cached Answer (TTL=300s)
    Stub-->>App: 203.0.113.20
```

### B. Essential Record Types

| Record | Purpose | Example / Production Gotcha |
| :---: | :--- | :--- |
| `A` / `AAAA` | Hostname → IPv4 / IPv6 | `api.nexusflow.example → 203.0.113.20` |
| `CNAME` | Alias → another hostname | **Cannot exist at zone apex** (`nexusflow.example`) — violates RFC! Use cloud `ALIAS`/flattening |
| `NS` / `SOA` | Zone delegation & zone authority/negative-TTL metadata | High negative cache TTL makes typo rollbacks painful |
| `TXT` | Verification, SPF, DKIM, DMARC | Essential for email deliverability & ACME DNS-01 TLS certs |
| `MX` | Mail server routing + priority | Lower number = higher priority |
| `PTR` | Reverse DNS (IP → hostname) | Used by email reputation & audit logs |
| `CAA` | Restricts which Certificate Authorities may issue TLS certs | `0 issue "letsencrypt.org"` — blocks rogue cert issuance! |
| `SRV` | Service discovery (`host:port`) | Internal service registries, Kerberos, legacy Consul |

**Linux Resolution Order (`/etc/nsswitch.conf`):**
```text
hosts: files dns
```
`files` checks `/etc/hosts` first, then `dns` consults `/etc/resolv.conf` (managed by `systemd-resolved` stub `127.0.0.53` on Ubuntu 24.04/26.04!). **DNS debugging rule:** check `resolvectl status` on Ubuntu—editing `/etc/resolv.conf` directly gets overwritten on reboot.

> **Kubernetes `ndots:5` Gotcha (Preview for Phase 12):** Inside K8s pods, `/etc/resolv.conf` sets `ndots:5`, causing a call to `api.openai.com` (only 2 dots) to fire 4 extra search-domain lookups before trying the absolute domain—tripling latency and CoreDNS load! Append a trailing dot (`api.openai.com.`) or lower `ndots` when making high-QPS external API/LLM calls.

---

## 2.4 DHCP, ARP, and IP Routing (Topics 6–8)

### A. DHCP (Dynamic Host Configuration Protocol — UDP 67/68)
Assigns IP address, subnet mask, default gateway, DNS servers, and lease time via the 4-step **DORA** handshake:
1. **D**iscover (client broadcasts `255.255.255.255:67`)
2. **O**ffer (DHCP server offers candidate IP + lease)
3. **R**equest (client formally requests that IP)
4. **A**cknowledge (server commits lease; client binds IP)

### B. ARP (Address Resolution Protocol — L2/L3 Bridge)
Within a single broadcast subnet (`10.20.1.0/24`), Ethernet switches forward by **MAC address**, not IP. To send a frame to `10.20.1.1` (default gateway), the host checks its ARP/neighbor cache (`ip neigh`) and, if missing, broadcasts *"Who has 10.20.1.1? Tell 10.20.1.15"*. IPv6 replaces ARP with **NDP** (Neighbor Discovery Protocol) using ICMPv6 multicast.

### C. Routing & Longest-Prefix Match

When a Linux host transmits a packet, the kernel checks the routing table (`ip route show`) and selects the **most specific matching prefix** (**longest-prefix match**):
- `10.20.1.0/24 dev eth0 proto kernel src 10.20.1.15` → direct L2 delivery (no router needed)
- `10.30.0.0/16 via 10.20.1.254 dev wg0` → static VPN route (`/16` beats `/0`)
- `default via 10.20.1.1 dev eth0` → `0.0.0.0/0` fallback gateway for the Internet

```bash
# Modern iproute2 commands (NEVER rely on deprecated net-tools: ifconfig, route, arp, netstat!)
ip -br addr show                   # Concise interface + IPv4/IPv6 overview
ip route show                      # Routing table
ip route get 1.1.1.1               # Exact route, src IP, and egress interface kernel will pick!
ip neigh show                      # ARP / IPv6 NDP neighbor cache
resolvectl status                  # Ubuntu systemd-resolved active DNS servers
```

> **Legacy vs. Modern Shift:** Replace deprecated `ifconfig`, `route`, `arp`, and `netstat` (`net-tools`) with **`ip addr`**, **`ip route`**, **`ip neigh`**, and **`ss`** (`iproute2`), which talk directly to Linux Netlink sockets and handle IPv6, policy routing, and high connection counts accurately.
