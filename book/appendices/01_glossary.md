# Appendix A — Glossary of Terms

*(Complete glossary covering Front Matter through Phase 20 — all 20 phases consolidated.)*

| Term | Definition | Phase |
| :--- | :--- | :---: |
| **AppArmor** | Path-based Linux Security Module (LSM) providing Mandatory Access Control (MAC) on Ubuntu and Debian. | 01 |
| **cgroups v2** | Unified Linux kernel resource-control hierarchy (`/sys/fs/cgroup`) enforcing CPU, memory, I/O, PID limits, and Pressure Stall Information (PSI). | 01 |
| **Chrony** | NTP/NTS time-synchronization daemon; default on Ubuntu 26.04 LTS (replacing `systemd-timesyncd`) and RHEL. | 01 |
| **DAC (Discretionary Access Control)** | Standard POSIX owner/group/other (`rwx`) permission model controlled by resource owners. | 01 |
| **D-State (Uninterruptible Sleep)** | Process state blocked in kernel I/O; contributes to Linux load average and cannot be terminated by `SIGKILL` until I/O resolves. | 01 |
| **Ed25519** | Modern, fast, side-channel-resistant elliptic-curve SSH signature algorithm replacing RSA-2048 and removed DSA. | 01 |
| **EEVDF** | *Earliest Eligible Virtual Deadline First* CPU scheduler that replaced CFS as the Linux default `SCHED_NORMAL` scheduler in kernel 6.6. | 01 |
| **FHS (Filesystem Hierarchy Standard)** | Convention defining Linux directory roles (`/etc`, `/var`, `/opt`, `/usr`, `/run`, etc.). Modern distros merge `/bin`, `/sbin`, and `/lib` into `/usr/*`. | 01 |
| **Hard Link** | Additional directory entry pointing to the same inode number within a single filesystem. | 01 |
| **Inode** | Kernel filesystem metadata record storing permissions, ownership, timestamps, link count, size, and block pointers (excluding filename). | 01 |
| **Inode Exhaustion** | Outage where millions of tiny files consume 100% of filesystem inodes (`df -i`), causing `No space left on device` even with free bytes remaining. | 01 |
| **LSM (Linux Security Module)** | Kernel hook framework supporting Mandatory Access Control engines like SELinux and AppArmor. | 01 |
| **LVM (Logical Volume Manager)** | Abstraction stacking Physical Volumes (PV) → Volume Groups (VG) → Logical Volumes (LV) enabling online storage expansion and snapshots. | 01 |
| **`mlkem768x25519-sha256`** | Hybrid post-quantum key exchange algorithm enabled by default in OpenSSH 10.0+ (combining ML-KEM-768 with X25519). | 01 |
| **Namespaces** | Kernel isolation primitives (`pid`, `net`, `mnt`, `ipc`, `uts`, `user`, `cgroup`, `time`) scoping what a process can observe. | 01 |
| **NTS (Network Time Security)** | Cryptographically authenticated extension to NTP preventing clock-spoofing attacks. | 01 |
| **OOM Killer** | Kernel mechanism terminating processes (`SIGKILL`, exit `137`) when host or cgroup v2 memory (+ swap) is exhausted. | 01 |
| **Page Cache** | Reclaimable RAM buffer caching disk file contents to accelerate reads and writes. | 01 |
| **PID 1** | First user-space process launched by the kernel (typically `systemd` on server VMs); starts services and reaps orphan processes. | 01 |
| **PSI (Pressure Stall Information)** | Kernel telemetry (`/proc/pressure/{cpu,memory,io}`) quantifying time tasks wait on contended resources. | 01 |
| **PTY / TTY** | Pseudo-terminal / teletype device mediating terminal line discipline, signals, and interactive sessions. | 01 |
| **`sched_ext`** | Linux 6.12+ extensible scheduler class allowing custom BPF CPU schedulers with EEVDF as safe fallback. | 01 |
| **SELinux** | Label/type-based Linux Security Module enforcing Mandatory Access Control on RHEL, Rocky, Alma, and Fedora. | 01 |
| **SGID / SUID / Sticky** | Special POSIX bits: `2000` (group inheritance/EGID), `4000` (run as owner EUID), `1000` (restrict deletion in shared dirs like `/tmp`). | 01 |
| **`ssh.socket`** | `systemd` socket-activation unit managing OpenSSH port binding by default on Ubuntu 24.04/26.04 LTS. | 01 |
| **`sshd-auth` / `sshd-session`** | Privilege-separated OpenSSH binaries (`sshd-session` in 9.8+, `sshd-auth` in 10.0+) isolating pre-auth parsing from authenticated sessions. | 01 |
| **Symbolic Link (Symlink)** | Special file storing a pathname pointer to another file or directory across filesystems. | 01 |
| **USE Method** | Troubleshooting framework inspecting **U**tilization, **S**aturation, and **E**rrors for every system resource. | 01 |
| **Zombie Process (`Z`)** | Terminated process retaining a PID table entry until its parent reads its exit status via `wait()`. | 01 |
| **ALPN** | Application-Layer Protocol Negotiation TLS extension selecting `h2` vs `http/1.1` during handshake with zero extra round-trip. | 02 |
| **ARP / NDP** | Protocols resolving IPv4 (ARP broadcast) and IPv6 (NDP ICMPv6 multicast) addresses to L2 MAC addresses on a local link. | 02 |
| **CIDR** | Classless Inter-Domain Routing (`A.B.C.D/N`), specifying network prefix length and host address pool size (`2^(32-N)`). | 02 |
| **`conntrack`** | Linux kernel connection-tracking table powering stateful firewalls (`nftables`) and NAT translation. | 02 |
| **DORA** | Four-step DHCP lease exchange: **D**iscover, **O**ffer, **R**equest, **A**cknowledge. | 02 |
| **`epoll`** | Linux O(1) I/O readiness notification API allowing event-driven servers like Nginx to handle massive concurrency on few workers. | 02 |
| **HTTP/3 (QUIC)** | HTTP over encrypted UDP streams with built-in TLS 1.3, eliminating TCP head-of-line blocking on lossy networks. | 02 |
| **mTLS (Mutual TLS)** | TLS where both server and client present and verify X.509 certificates for strong bidirectional identity. | 02 |
| **NAT (SNAT/DNAT/PAT)** | Rewriting source/destination IPs and ports across private/public boundaries via `conntrack`. | 02 |
| **`nftables`** | Unified modern Linux packet-filtering framework replacing legacy `iptables`/`ip6tables`/`arptables`/`ebtables`. | 02 |
| **Reverse Proxy** | Server-side intermediary handling TLS termination, routing, load balancing, header sanitization, rate limiting, and buffering. | 02 |
| **SAN (Subject Alternative Name)** | X.509 certificate extension specifying valid DNS names and IPs (replaces legacy `CN`). | 02 |
| **SNI (Server Name Indication)** | TLS `ClientHello` field identifying target hostname so one IP:443 can serve multiple certificates. | 02 |
| **SSE (Server-Sent Events)** | Long-lived HTTP response stream (`text/event-stream`) widely used for real-time LLM token streaming; requires `proxy_buffering off`. | 02 |
| **`TIME_WAIT`** | TCP post-close state (`2*MSL`, ~60s on Linux) held by the active closer to prevent stale packet collision; mitigated on proxies via upstream `keepalive`. | 02 |
| **WireGuard** | High-speed, minimal in-kernel Linux VPN protocol using Noise/Curve25519/ChaCha20-Poly1305. | 02 |
| **`actions/checkout@v7`** | Current GitHub Actions checkout action (Node 24) refusing untrusted fork PR checkouts under `pull_request_target`/`workflow_run` by default. | 03 |
| **`blob` / `tree` / `commit` / `tag`** | Git's four immutable content-addressable object types stored inside `.git/objects`. | 03 |
| **Conventional Commits** | Structured commit-message convention (`feat`, `fix`, `feat!`, `BREAKING CHANGE`) driving automated SemVer bumps and changelogs. | 03 |
| **DORA Metrics** | Four software delivery performance metrics: deployment frequency, lead time for changes, change failure rate, and MTTR. | 03 |
| **`--force-with-lease`** | Safe rewritten-history push that aborts if the remote branch changed unexpectedly since last fetch. | 03 |
| **Push Protection** | GitHub secret-scanning guardrail rejecting pushes containing plaintext credentials before they enter Git history. | 03 |
| **`reflog`** | Local log of `HEAD` and branch-ref movements enabling recovery of deleted branches or reset commits for ~30–90 days. | 03 |
| **`reftable`** | Binary Git reference backend (default in upcoming Git 3.0) replacing loose files/packed-refs for speed and case-insensitive OS safety. | 03 |
| **Repository Rulesets** | Modern GitHub branch/tag/push governance mechanism supporting rule layering, `evaluate` dry-run mode, and org-wide enforcement. | 03 |
| **`rerere`** | *Reuse Recorded Resolution* — Git cache remembering prior manual conflict resolutions across rebases. | 03 |
| **SemVer 2.0.0** | `MAJOR.MINOR.PATCH` versioning contract communicating breaking changes, compatible features, and fixes. | 03 |
| **Trunk-Based Development** | Branching strategy integrating tiny short-lived branches continuously into an always-deployable `main` trunk behind feature flags. | 03 |
| **`zdiff3`** | Git conflict marker style showing `ours`, common ancestor `base`, and `theirs` for accurate 3-way resolution. | 03 |
| **3-2-1-1-0 Backup Rule** | 3 copies, 2 media types, 1 off-site, 1 immutable/WORM copy, 0 errors on automated restore tests. | 04 |
| **Atomic Write** | Writing data to a temp file and renaming (`mv`/`os.replace`) on the same filesystem so readers never observe truncated content. | 04 |
| **Dead-Man's Switch** | Heartbeat monitoring alerting when an expected periodic job success ping *fails to arrive* (catches silent cron/timer death). | 04 |
| **Exponential Backoff + Jitter** | Retry delay doubling per attempt plus random spread, preventing thundering-herd retry storms against recovering APIs. | 04 |
| **`flock`** | Advisory file-locking utility preventing overlapping executions of scheduled maintenance/cron scripts. | 04 |
| **Idempotency** | Property where executing an operation 1× or N× yields the identical final state with no duplicate side effects. | 04 |
| **Tar-Slip** | Archive extraction vulnerability where `../` member paths escape the destination directory; mitigated by `filter="data"` + resolved-prefix validation. | 04 |
| **`uv` / `ruff`** | Fast Rust-based Python package/project manager (`uv 0.13.x`) and linter/formatter (`ruff 0.17.8`) from Astral. | 04 |
| **Ansible Vault** | AES-256 encryption mechanism protecting secrets inside Ansible YAML variables/files. | 05 |
| **Dynamic Inventory** | Plugin (e.g., `amazon.aws.aws_ec2`) querying live cloud APIs instead of maintaining stale static host IP lists. | 05 |
| **FQCN (Fully Qualified Collection Name)** | Explicit `<namespace>.<collection>.<module>` identifier (e.g., `ansible.builtin.template`) required for deterministic Ansible playbooks. | 05 |
| **Molecule** | Official Ansible role testing framework validating syntax, convergence, idempotence (`changed=0`), and assertions in disposable environments. | 05 |
| **BOM (Bill of Materials)** | Maven POM imported with `scope=import` aligning compatible versions of related libraries in one place. | 06 |
| **Clean as You Code** | SonarQube methodology enforcing strict quality gates on new/modified code without blocking legacy backlogs. | 06 |
| **JaCoCo (`0.8.16`)** | Java bytecode instrumentation tool producing line/branch test-coverage reports and hard CI ratio gates. | 06 |
| **JUnit `6.1.3`** | Current unified JUnit major generation (Java 17+ baseline) aligning Platform, Jupiter, and Vintage versions. | 06 |
| **SCA (Software Composition Analysis)** | Automated scanning of direct and transitive dependencies for known CVEs and license risks (e.g., Trivy `fs`, OWASP Dependency-Check). | 06 |
| **Testcontainers** | Library launching disposable real Docker services (PostgreSQL, Redis, Kafka) during integration tests (`*IT.java`). | 06 |
| **Artifact Attestation** | Cryptographic SLSA provenance statement (via `actions/attest-build-provenance@v4` / `actions/attest`) proving which repo/commit/workflow built an artifact. | 07 |
| **Composite Action** | Reusable bundle of sequential shell/action steps (`action.yml`) invoked inside a single GitHub Actions job. | 07 |
| **OIDC Federation** | Keyless short-lived cloud auth exchanging a signed GitHub JWT (`id-token: write`) for temporary AWS STS credentials instead of static access keys. | 07 |
| **"Pwn Request"** | Supply-chain exploit where `pull_request_target`/`workflow_run` checks out untrusted fork PR code with elevated secrets/write tokens. | 07 |
| **Reusable Workflow (`workflow_call`)** | Parameterized multi-job GitHub Actions pipeline shared across repositories with explicit inputs, outputs, and secrets. | 07 |
| **SHA Pinning** | Referencing third-party GitHub Actions by immutable 40-char commit SHA rather than mutable `@vX` tags to stop supply-chain hijacks. | 07 |
| **JCasC** | *Jenkins Configuration as Code* — YAML-based declarative management of Jenkins controllers, RBAC, credentials bindings, and libraries. | 08 |
| **Shared Library (Jenkins)** | Versioned external Groovy repo (`vars/*.groovy`) standardizing CI/CD pipeline logic across many microservice repositories. | 08 |
| **BuildKit** | Modern Docker build engine supporting parallel stages, `--mount=type=cache`, `--mount=type=secret`, SBOMs, and provenance. | 09 |
| **KRaft** | Kafka Raft metadata consensus mode replacing Apache ZooKeeper (mandatory in Kafka 4.x). | 09 |
| **Multi-Stage Build** | Dockerfile pattern compiling in a heavy SDK stage and copying only final runtime artifacts into a minimal non-root image. | 09 |
| **Valkey** | Linux Foundation open-source drop-in alternative to Redis. | 09 |
| **AWS Provider v6** | Terraform/OpenTofu AWS provider adding per-resource `region` attributes and `@<regionID>` import suffixes. | 10 |
| **`use_lockfile = true`** | Native S3 `.tflock` state locking in Terraform 1.10+ and OpenTofu, retiring legacy DynamoDB lock tables. | 10 |
| **Confused Deputy (IAM)** | Attack where a service is tricked by another account into misusing a role; mitigated with `aws:SourceAccount`/`aws:SourceArn`. | 11 |
| **IMDSv2** | Session-token-based EC2 Instance Metadata Service preventing SSRF credential theft (`http_tokens = "required"`). | 11 |
| **S3 Gateway Endpoint** | Free VPC route keeping private-subnet S3 traffic inside AWS without NAT Gateway per-GB data fees. | 11 |
| **Gateway API** | Modern Kubernetes traffic-routing standard (`Gateway`, `HTTPRoute`) superseding classic Ingress and retired `kubernetes/ingress-nginx` (EOL Mar 2026). | 12 |
| **Karpenter** | High-speed Kubernetes node autoscaler provisioning right-sized EC2/Spot/Graviton/GPU nodes directly. | 12 |
| **PSS (`restricted`)** | Pod Security Standards strictest profile enforcing non-root, `readOnlyRootFilesystem`, dropped capabilities, and `RuntimeDefault` seccomp. | 12 |
| **Argo CD (`v3.6.7`)** | Declarative pull-based GitOps continuous-delivery controller reconciling Kubernetes clusters continuously to Git state. | 13 |
| **`ApplicationSet`** | Argo CD CRD generating multi-environment/multi-cluster `Application` objects automatically from generators. | 13 |
| **Progressive Delivery** | Canary/Blue-Green traffic shifting with automated metric-driven rollback (e.g., Argo Rollouts + Prometheus). | 13 |
| **Golden Signals** | Google SRE core metrics: Latency, Traffic, Errors, and Saturation. | 14 |
| **OpenTelemetry (OTel)** | Vendor-neutral standard collecting and exporting metrics, logs, and traces via OTLP. | 14 |
| **SLI / SLO / SLA** | Service Level Indicator (measurement), Objective (internal target + error budget), and Agreement (contractual commitment). | 14 |
| **Cosign (`v3.1.7`)** | Sigstore tool for keyless OIDC container/artifact signing and verification bundles. | 15 |
| **Kyverno (`v1.20.0`)** | Kubernetes Policy-as-Code engine using CEL-based `ValidatingPolicy` (replacing legacy `ClusterPolicy`). | 15 |
| **OpenBao (`v2.7.4`)** | Linux Foundation open-source fork of HashiCorp Vault (`v2.2.3`) with PQC ML-DSA/ML-KEM support. | 15 |
| **SBOM** | Software Bill of Materials (SPDX/CycloneDX JSON) inventorying every package and transitive library in an artifact. | 15 |
| **DVC (`v3.67.1`)** | Data Version Control tracking lightweight dataset hashes in Git while storing large blobs in S3/object storage. | 16 |
| **MLflow (`v3.18.2`)** | Experiment tracking, evaluation, LLM tracing, and model registry using `@champion`/`@challenger` aliases. | 16 |
| **Training-Serving Skew** | Accuracy drop caused by inconsistent feature computation between offline training and online serving. | 16 |
| **Data Drift / Concept Drift** | Shift in input distribution `P(X)` (measured via PSI/KS/Evidently) vs. shift in target mapping `P(Y\|X)` (needs labels). | 17 |
| **KServe (`v0.17`)** | CNCF Kubernetes serving standard adding GenAI-first `LLMInferenceService` CRD and KV-cache-aware routing. | 17 |
| **PSI (Population Stability Index)** | Distribution-shift metric (`<0.10` stable, `0.10–0.25` warn, `>=0.25` critical drift/retrain). | 17 |
| **TorchServe (Deprecated)** | PyTorch model server **archived Aug 7, 2025** — superseded by Triton, LitServe, Ray Serve, BentoML, or KServe. | 17 |
| **KV Cache / PagedAttention** | Cached attention key/value tensors stored in paged GPU memory blocks (vLLM) to avoid recomputing prompt history. | 18 |
| **Quantization (`FP8`/`INT4`)** | Lowering weight precision (2B→1B→0.5B per param) to fit larger LLMs in GPU VRAM with higher throughput. | 18 |
| **TPM (Tokens Per Minute)** | Token-aware rate-limiting unit preventing giant prompts from exhausting GPU compute and budgets. | 18 |
| **TTFT / TPOT** | *Time To First Token* (prefill, compute-bound) vs. *Time Per Output Token* (decode, memory-bandwidth-bound). | 18 |
| **vLLM (`v0.35.0`)** | High-throughput open-source LLM serving engine using PagedAttention and continuous batching. | 18 |
| **HITL (Human-in-the-Loop)** | Approval gate pausing high-risk agent tool calls (refunds, deletes, deploys) until a human explicitly approves or rejects. | 19 |
| **Hybrid Search / RRF** | Combining dense vector similarity with BM25 lexical search via *Reciprocal Rank Fusion* (`sum(1/(k + rank))`) without brittle score normalization. | 19 |
| **Indirect Prompt Injection** | Attack hiding malicious instructions inside retrieved documents, emails, or web pages to hijack an agent's tool calls. | 19 |
| **Langfuse (`v4`)** | OpenTelemetry-native LLM/agent observability platform capturing spans, retrieval latency, tool payloads, token cost, and evaluations. | 19 |
| **pgvector (`v1.0.0`) / Qdrant (`v1.20.4`)** | Vector DB options: `pgvector` for transactional Postgres ACL joins (HNSW iterative scans); `Qdrant` for high-scale filtered hybrid BM25+dense search with TurboQuant. | 19 |
| **Temporal (`v1.33.0`)** | Durable execution engine checkpointing multi-step agent workflows so crashes, timeouts, and long HITL pauses resume safely without duplicate side effects. | 19 |
| **Blameless Postmortem** | Structured 48-hour SEV-1/2 review focused on system and guardrail gaps rather than individual blame, producing owned preventive tests/alerts. | 20 |
| **Burn Rate (SLO)** | Rate at which a service consumes its error budget relative to a 30-day window (`14.4×` fast burn pages 24×7; `6×` slow burn opens a ticket). | 20 |
| **FinOps** | Cloud & AI financial engineering discipline balancing reliability, speed, and cost via tagging, S3 Gateway Endpoints, Spot/Graviton, FP8 quantization, and LLM routing/budget caps. | 20 |
| **KEDA** | Kubernetes Event-driven Autoscaler scaling Kafka/RabbitMQ/Temporal workers based on queue depth or consumer lag rather than CPU alone. | 20 |
| **OpenSearch / ELK** | Full-text Lucene-based log search and analytics stack complementing label-indexed **Loki** for compliance/SIEM regex queries. | 20 |
| **RPO / RTO** | *Recovery Point Objective* (max tolerable data loss window) and *Recovery Time Objective* (max tolerable downtime to restore service). | 20 |
| **Warm Standby / Pilot Light** | Multi-region DR patterns balancing recovery speed and cost: warm standby keeps minimal live capacity; pilot light replays/scales from immutable backups on failover. | 20 |
