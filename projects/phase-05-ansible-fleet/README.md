# NexusFlow Multi-Node Ansible Fleet Automation — Phase 05 Project

Converges **Phases 01–04** baselines across `edge`, `app`, and `ops` Linux hosts using **`ansible-core 2.22`** conventions (FQCNs, `host_key_checking = True`, pre-flight `validate:`, dynamic `amazon.aws.aws_ec2` inventory, `serial: 1` rolling updates, Molecule verification).

## Offline Validation
```bash
python scripts/validate_ansible_repo.py
python -m unittest discover -s tests -v
```
## Control-Node Execution (Linux / WSL2 with `ansible-core`)
```bash
ansible-galaxy collection install -r requirements.yml
ansible-lint
ansible-playbook playbooks/site.yml --check --diff
molecule test
```
