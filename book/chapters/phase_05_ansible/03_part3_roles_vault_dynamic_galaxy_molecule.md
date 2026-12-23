# Phase 05 (Part 3) — Roles, Vault, Dynamic Inventory, Galaxy, Molecule, and Production Ops

## 5.5 Reusable Roles (Topic 17)

Standard Ansible role layout encapsulates one concern cleanly (single responsibility):

```text
roles/<role_name>/
├── defaults/main.yml    # Safe overridable defaults
├── vars/main.yml        # Internal role constants
├── tasks/main.yml       # Ordered idempotent tasks (FQCNs only)
├── handlers/main.yml    # Reload/restart handlers
├── templates/*.j2       # Jinja2 config templates
├── files/               # Static copied files
└── meta/main.yml        # Role dependencies & platform metadata
```

## 5.6 Ansible Vault (Topic 18)

**Never commit plaintext secrets into Git!** Encrypt sensitive YAML files (or individual inline strings with `!vault`) using **AES-256** via `ansible-vault`:

```bash
ansible-vault create inventories/prod/group_vars/all/vault.yml
ansible-vault encrypt_string --vault-id prod@prompt 's3cr3t-value' --name 'db_password'
ansible-playbook -i inventories/prod/aws_ec2.yml playbooks/site.yml --vault-id prod@prompt
```

Always add **`no_log: true`** on tasks handling passwords, API tokens, or private keys so CI/terminal output never leaks decrypted values!

## 5.7 Dynamic Inventory & Ansible Galaxy (Topics 19–20)

Cloud fleets scale up and down continuously—static IP files go stale immediately. Use **dynamic inventory plugins** (filenames ending in `.aws_ec2.yml`!) and pin collections inside **`requirements.yml`**:

```yaml
# requirements.yml
collections:
  - name: ansible.posix
    version: ">=1.5.4"
  - name: community.general
    version: ">=9.0.0"
  - name: amazon.aws
    version: ">=8.0.0"
```

```bash
ansible-galaxy collection install -r requirements.yml
ansible-inventory -i inventories/prod/aws_ec2.yml --graph
```

## 5.8 Molecule Testing & Production Practices (Topics 21–22)

**Molecule** tests Ansible roles end-to-end inside disposable Docker/Podman/VM containers following:
`dependency → syntax → create → prepare → converge → idempotence (MUST report changed=0!) → verify → destroy`.

```mermaid
flowchart LR
    LINT["ansible-lint + --syntax-check"] --> MOL["Molecule: Create Disposable Container"]
    MOL --> CONV["Converge (Run Role #1)"]
    CONV --> IDEM["Idempotence Check (Run Role #2 -> changed=0!)"]
    IDEM --> VER["Verify (assert sshd -t / nginx -t / ports)"]
    VER --> DRY["Staging: --check --diff"]
    DRY --> ROLL["Prod Rolling Update (serial: 1, max_fail_percentage: 0)"]
```

**Production Fleet Safety Controls:**
- **Rolling updates:** Set `serial: 1` (or `serial: "25%"`) and `max_fail_percentage: 0` so a broken deploy stops at node 1 instead of taking down 100% of production!
- **Dry-run preview:** Run `ansible-playbook ... --check --diff` before applying prod changes (detects drift safely!).
- **Execution Environments (EEs):** Package `ansible-core`, pinned collections, and Python libs inside a signed OCI container (Phase 09) so every CI runner executes identical tooling.
- **Scale & Speed:** Enable SSH `ControlMaster=auto`, `pipelining = True`, `forks = 20`, and `gathering = smart` fact caching.
