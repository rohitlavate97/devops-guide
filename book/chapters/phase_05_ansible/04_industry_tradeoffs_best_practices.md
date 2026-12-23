# Phase 05 (Part 4) — Industry Application, Trade-Offs, and Best Practices

## 5.9 Industry-Level Application (Section D)

| Org / Context | How Ansible Is Used |
| :--- | :--- |
| **Startups** | Bootstraps 3–15 VMs with hardening, Nginx, Docker, and monitoring timers in minutes |
| **SaaS** | Pairs **Terraform** (provision VPC/EC2, Phase 10) → **Packer + Ansible** (bake immutable Golden AMIs!) |
| **FinTech** | CIS/STIG hardening roles, strict **ansible-lint** + Molecule gates, Vault + AWX/AAP RBAC audit trails |
| **AI / GPU Clusters** | Automates NVIDIA driver pinning, CUDA toolkit, NCCL sysctls, XFS NVMe mounts, and `dcgm-exporter` consistently across bare-metal/EC2 GPU fleets |

## 5.10 Trade-Off Analyses (Section E)

### Ansible vs. Terraform vs. Puppet/Chef vs. Immutable Images (`Packer` / `bootc`)

| Tool | Primary Job | Agent Needed? | Best Fit |
| :--- | :--- | :---: | :--- |
| **Terraform / OpenTofu (Phase 10)** | **Provision infrastructure** (VPCs, EC2, RDS, IAM, EKS) | No (Cloud API) | Declarative lifecycle state graph |
| **Ansible (Phase 05)** | **Configure inside OS** (packages, files, users, systemd, patching) | **No (SSH/SSM)** | Mutable fleets & AMI baking |
| **Puppet / Chef** | Continuous pull-based convergence | Yes (agent daemon) | Huge legacy fleets needing strict auto-remediation every 30 min |
| **Immutable Images / K8s (Phases 09–13)** | **Replace, never mutate** | Container runtime | Cloud-native microservices eliminating OS drift entirely |

> **Engineering Verdict:** Do **not** use Ansible to create AWS VPCs/RDS when Terraform owns state graphs, and do **not** run Ansible inside running Docker containers. Use **Terraform** to create servers + **Packer/Ansible** to bake hardened OS baselines + **Kubernetes/GitOps** for modern stateless app rollouts!

## 5.11 Production Best Practices Checklist (Section G)

- [ ] **FQCNs everywhere** (`ansible.builtin.*`, `ansible.posix.*`); pin collections in `requirements.yml`.
- [ ] **`host_key_checking = True`** in `ansible.cfg`; SSH `pipelining` + `ControlMaster` enabled.
- [ ] **Never commit plaintext secrets** — use `ansible-vault` or fetch dynamically from Vault/AWS Secrets Manager + **`no_log: true`**.
- [ ] **Pre-flight `validate:`** on every critical config template (`sshd -t`, `nginx -t`, `visudo -cf`, `nft -c`).
- [ ] **Molecule `idempotence` test** must pass `changed=0` on second run; enforce `ansible-lint` in PR CI.
- [ ] **`serial` + `max_fail_percentage: 0`** on production restarts/upgrades; run `--check --diff` for drift visibility.
