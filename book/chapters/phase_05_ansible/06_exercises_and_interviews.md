# Phase 05 (Part 6) — Practical Exercises and Interview Preparation

## 5.12 Hands-On Practical Exercises (Section H)
- **Beginner:** (1) Convert an INI inventory to YAML; (2) run `ansible all -m ansible.builtin.ping` against a local Vagrant/Docker lab; (3) write an idempotent `user` + `group` playbook; (4) test `group_vars` vs `host_vars` vs `-e` extra-var precedence.
- **Intermediate:** (5) Add a `firewall_nft` role deploying Phase 02 `nftables-edge.conf` with `validate: "nft -c -f %s"`; (6) encrypt a DB password with `ansible-vault encrypt_string` and add `no_log: true`; (7) run `site.yml --check --diff` against 2 VMs and prove run #2 reports `changed=0`; (8) test `ansible-lint` locally and fix any warning.
- **Advanced:** (9) Run full **`molecule test`** against a systemd-enabled Ubuntu container; (10) configure **`amazon.aws.aws_ec2`** dynamic inventory against tagged EC2 instances; (11) simulate a failing `app-01` health check during `rolling_app_update.yml` and confirm `app-02` is untouched; (12) build a containerized **Execution Environment** pinning `ansible-core 2.22` + `requirements.yml`.

## 5.13 Interview Preparation (Section I)
1. **Agentless vs. Agent-Based (Ansible vs. Puppet/Chef)?** Ansible pushes modules via SSH/WinRM/SSM—zero daemon footprint or agent CVE patching on targets. Puppet/Chef pull continuously for self-healing at large scale.
2. **Explain idempotency & `changed_when`.** Converging twice yields `changed=0` on run #2. `ansible.builtin.command`/`shell` always assume `changed=true` unless you specify `changed_when: false` (read-only checks) or a truthful condition.
3. **Why use `defaults/main.yml` instead of `vars/main.yml` in a role?** `defaults/` has the *lowest* precedence so consumers easily override it in `group_vars`/`host_vars`; `vars/` overrides inventory vars, making roles rigid.
4. **How do handlers behave when a play fails halfway?** By default, queued handlers do *not* run after a task failure—leaving configs changed without reloading (use `force_handlers: true` carefully or `meta: flush_handlers`).
5. **What does `serial: 1` + `max_fail_percentage: 0` guarantee?** Updates one host at a time and aborts immediately on the first host failure, keeping remaining replicas serving traffic.
6. **How do you prevent secret leaks in Ansible logs?** Encrypt with `ansible-vault` (AES-256) or fetch from Vault/Secrets Manager at runtime, AND set `no_log: true` on every task touching secret values.
7. **Ansible vs. Terraform — which creates an EC2 instance and VPC?** **Terraform** owns stateful cloud API provisioning; **Ansible** configures OS internals (or bakes Golden AMIs via Packer).
8. **Why does `validate:` on `template:` prevent outages?** Renders to a temp file and executes e.g. `sshd -t -f %s` or `nginx -t` *before* moving over the live config—bad syntax fails safely with zero reload or lockout!
9. **What is Molecule's `idempotence` stage?** Re-runs the converge playbook immediately after the first run and fails CI if *any* task still reports `changed`.
10. **Why is `host_key_checking = False` dangerous?** Disables SSH host verification, enabling man-in-the-middle interception of root/sudo credentials and pushed modules.
