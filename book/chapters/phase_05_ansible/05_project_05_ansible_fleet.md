# Phase 05 (Part 5) — Industry Project 05: NexusFlow Multi-Node Ansible Fleet Automation

> **Project Directory:** `projects/phase-05-ansible-fleet/`  
> **Builds On:** Phases 01–04 (`nexus-toolkit` units, OpenSSH hardening, NGINX 1.30 configs, `ansible-core 2.22`)

---

## 1. Business Scenario & 2. Problem
**NexusFlow** now runs 4+ Linux servers (`edge-01`, `app-01`, `app-02`, `ops-01`). Applying Phase 01 SSH hardening, Phase 02 NGINX 1.30, and Phase 04 timers manually causes silent drift, inconsistent OpenSSH drop-ins, and outage risk during patching.

## 3. Objectives & 4. Functional Requirements
Automate idempotent multi-node convergence across `edge`, `app`, and `ops` groups with:
- FR-01: Hardened SSH (`01-nexus-hardening.conf.j2` + `sshd -t` pre-flight `validate:`), `chrony`, `journald`, and non-login `nexusapp` (`common_hardening` role).
- FR-02: NGINX 1.30 `http2 on;` reverse proxy templated dynamically per inventory (`nginx_edge` role + `nginx -t` `validate:`).
- FR-03: Deployment of Phase 01 `systemd` health timer (`ops_toolkit` role with `meta: flush_handlers`).
- FR-04: Dynamic AWS EC2 inventory (`amazon.aws.aws_ec2`), pinned `requirements.yml`, rolling updates (`serial: 1`, `max_fail_percentage: 0`), Molecule scaffold, and offline static validator.

## 5. Non-Functional Requirements & 6. Technology Selection
- `host_key_checking = True`, `ForwardAgent=no`, `pipelining = True`, SSH ControlMaster, FQCNs exclusively, zero `ignore_errors: true`, AES-256 Ansible Vault pattern for secrets.
- **`ansible-core 2.22`** chosen for agentless SSH push convergence (pairing naturally with Terraform in Phase 10!).

## 7. Architecture Diagram & 8. Explanation

```mermaid
flowchart TB
    CTL["Control Node (ansible-core 2.22 + ansible-lint + Molecule)"]
    INV["Static Lab Inventory / Dynamic amazon.aws.aws_ec2"]
    SITE["playbooks/site.yml"]
    R1["Role: common_hardening (OpenSSH 01-, chrony, users, journald)"]
    R2["Role: ops_toolkit (Phase 01/04 timers & dirs)"]
    R3["Role: nginx_edge (NGINX 1.30 Jinja2 + validate)"]
    E1["edge-01 (10.20.0.10)"]
    A1["app-01 / app-02 (10.20.16.11-12)"]
    O1["ops-01 (10.20.64.10)"]

    CTL --> INV --> SITE
    SITE --> R1 & R2 & R3
    R1 & R2 --> E1 & A1 & O1
    R3 --> E1
```

## 9. Infrastructure & 10. Folder Structure
Control node: Linux/WSL2 with `ansible-core 2.22` (or Ansible 13+) + Python 3.12–3.14; managed nodes: Ubuntu 26.04/24.04 with SSH + Python 3. Layout: `ansible.cfg`, `requirements.yml`, `inventories/{lab,prod}/`, `playbooks/{site,rolling_app_update}.yml`, `roles/{common_hardening,nginx_edge,ops_toolkit}/`, `molecule/default/`, `scripts/validate_ansible_repo.py`, `tests/test_ansible_project.py`.

## 11–15. Install, Source & Execution
```bash
cd projects/phase-05-ansible-fleet
python3 scripts/validate_ansible_repo.py
python3 -m unittest discover -s tests -v
# On control node with Ansible installed:
ansible-galaxy collection install -r requirements.yml
ansible-playbook -i inventories/lab/hosts.yml playbooks/site.yml --check --diff
ansible-playbook -i inventories/lab/hosts.yml playbooks/rolling_app_update.yml
```

## 16. Testing and Validation
Verified offline against **Python 3.12.10**:
```text
OK: All Ansible FQCN, security, changed_when, dynamic inventory, and Jinja2 checks passed.
Ran 3 tests in 0.025s — OK
```
*(Live SSH convergence, `ansible-lint`, and `molecule test` require a Linux/WSL2 control node with `ansible-core` and Docker/VMs.)*

## 17. Failure Simulation & 18. Troubleshooting
- **Broken Jinja2 template syntax:** `validate: "/usr/sbin/sshd -t -f %s"` blocks overwriting live config—zero lockout!
- **Rolling failure on `app-01`:** `serial: 1` + `max_fail_percentage: 0` stops before touching `app-02`.
- **Second run reports `changed=1`:** Investigate which task lacks idempotency (usually an unguarded `command`/`shell` or timestamped line in template!).

## 19–22. Security, Performance, Cost & Production Deployment
- Security: `host_key_checking = True`, `ForwardAgent=no`, `01-` OpenSSH precedence, Vault + `no_log: true`.
- Performance: `pipelining = True`, `ControlMaster=auto`, `forks = 20`, fact caching (`jsonfile`).
- Cost: **$0** (open-source `ansible-core`). Graduate to **Packer Golden AMIs** (Phase 10–11) and **CI-run Ansible Execution Environments** (Phases 07 & 09).

## 23. Final Deliverables & 24. Interview Discussion
Complete multi-role Ansible fleet repo under `projects/phase-05-ansible-fleet/` (`3/3` offline unit tests passing). Highlight in interviews: **agentless push**, **pre-flight `validate:`**, **`meta: flush_handlers`**, **`serial: 1` + `max_fail_percentage: 0`**, **dynamic `aws_ec2` inventory**, and **Ansible vs Terraform separation of concerns**.
