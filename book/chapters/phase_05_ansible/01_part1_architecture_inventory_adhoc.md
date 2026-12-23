# Phase 05 — Ansible and Configuration Management

> **Verified Phase 05 Baseline (December 2026):**  
> **Engine:** **`ansible-core 2.22`** (latest stable, Nov 2026; prior maintained `2.21`/`2.20`), **Ansible 13+** community bundle (Python 3.12–3.14 control nodes)  
> **Ecosystem:** FQCN modules (`ansible.builtin.*`, `ansible.posix.*`, `amazon.aws.aws_ec2`), **Molecule**, **`ansible-lint`** (`ansible-dev-tools`)  
> **Phase Project:** `projects/phase-05-ansible-fleet/` — *NexusFlow Multi-Node Linux Fleet Automation*

---

## 5.1 Configuration Management & Ansible Architecture (Topics 1–6)

### A. Fundamentals

Managing one Ubuntu server with Bash (Phase 01) works. Managing **50 servers** by SSHing in and running scripts breaks fast—hosts drift silently, half-failed runs leave snowflakes, and every engineer installs slightly different Nginx or OpenSSH settings. **Configuration management** enforces **declarative, idempotent desired state** continuously across fleets.

**Why Ansible dominates:**
- **Agentless push architecture:** Only the **control node** needs Ansible + Python; **managed nodes** only need **SSH** (or WinRM / AWS SSM) and **Python 3**. Zero daemons to upgrade, patch, or crash on every server!
- **Human-readable YAML + Jinja2:** Readable by developers, SREs, and auditors alike.
- **Idempotent modules:** Running `site.yml` twice produces `changed=0` on the second run.

### B. Agentless Execution Architecture Diagram

```mermaid
flowchart LR
    subgraph CN["Control Node (Laptop / CI Runner / AWX)"]
        ANS["ansible-playbook (ansible-core 2.22)"]
        INV["Inventory (Static YAML / aws_ec2 Dynamic)"]
        PB["Playbooks / Roles / Jinja2 / Vault"]
        ANS --> INV
        ANS --> PB
    end

    subgraph MN["Managed Nodes (Ubuntu 26.04 / RHEL 10 — NO Agent!)"]
        E1["edge-01 (nginx_edge + hardening)"]
        A1["app-01 (order-service + toolkit)"]
        A2["app-02 (catalog-service + toolkit)"]
    end

    ANS -- "SSH ControlMaster (Ed25519 / ProxyJump) + Python module push" --> E1
    ANS -- "SSH / Python module -> execute -> JSON result -> cleanup" --> A1
    ANS -- "SSH / AWS SSM plugin" --> A2
```

**Execution Lifecycle per Task:**
1. Ansible compiles the task + variables into a self-contained Python module payload (`ansiballz`).
2. Copies it over multiplexed SSH (`ControlMaster` + `pipelining = True`) to a temp path on the managed node.
3. Executes it via remote Python, reads JSON status (`changed`, `failed`, facts), and deletes the temp payload.

## 5.2 Inventories, Ad-Hoc Commands, and Modules (Topics 7–9)

Prefer **YAML inventories** over legacy INI for clarity with nested groups, lists, and host/group variables (`inventories/lab/group_vars/<group>.yml`). Always write **FQCNs** (`ansible.builtin.apt`, `ansible.builtin.template`, `ansible.builtin.systemd_service` — never short deprecated names like `apt:` or `service:`!).

```bash
# Inspect resolved inventory graph & effective variables
ansible-inventory -i inventories/lab/hosts.yml --graph
ansible-inventory -i inventories/lab/hosts.yml --host edge-01

# Ad-hoc operational commands (quick fleet inspection — NEVER replace playbooks!)
ansible -i inventories/lab/hosts.yml all -m ansible.builtin.ping
ansible -i inventories/lab/hosts.yml app -m ansible.builtin.command -a "uptime"
ansible -i inventories/lab/hosts.yml all -b -m ansible.builtin.apt -a "update_cache=yes" --check
```

> **Security Rule:** Keep **`host_key_checking = True`** in `ansible.cfg` in production! Disabling it invites MITM attacks on SSH connections. Distribute known host keys via signed SSH host certs or bastion inventory verification.
