# Phase 05 (Part 2) — Playbooks, Variables, Conditions, Loops, Templates, and Handlers

## 5.3 Playbooks, Tasks, and Variable Precedence (Topics 10–12)

A **playbook** is an ordered list of **plays**, each mapping a group of inventory hosts to **tasks** (or **roles**).

**Practical Variable Precedence (Lowest → Highest — memorize the key tiers!):**
1. Role `defaults/main.yml` *(designed to be overridden!)*
2. Inventory `group_vars/all.yml` → `group_vars/<group>.yml` → `host_vars/<host>.yml`
3. Play `vars:` / `vars_files:`
4. Task `vars:` & `set_fact`
5. Role `vars/main.yml` *(hard to override—reserve for constants!)*
6. Extra vars (`-e key=val` CLI) — **always wins everything!**

```yaml
- name: Harden and configure edge tier
  hosts: edge
  become: true
  gather_facts: true
  vars:
    nginx_worker_connections: 4096
  tasks:
    - name: Install nginx and nftables on Debian/Ubuntu
      ansible.builtin.apt:
        name: [nginx, nftables, chrony]
        state: present
        update_cache: true
        cache_valid_time: 3600
      when: ansible_facts['os_family'] == 'Debian'
```

## 5.4 Conditions, Loops, Jinja2 Templates, and Handlers (Topics 13–16)

- **Conditions (`when:`):** Evaluate Jinja2 expressions *without* extra `{{ }}` (`when: ansible_facts['os_family'] == 'Debian'`).
- **Loops (`loop:`):** Replaced legacy `with_items`. Use `loop_control: { label: "{{ item.name }}" }` when iterating dicts so terminal logs stay readable (and add `no_log: true` when looping over secrets!).
- **Jinja2 Templates (`.j2`):** Render config files dynamically with `# {{ ansible_managed }}` headers and **syntax validation BEFORE replacing live configs** (`validate: "sshd -t -f %s"` or `validate: "nginx -t -c %s"`!).
- **Handlers (`notify:`):** Run **once at the end of a play** *only if* a notifying task reported `changed`. Use `ansible.builtin.meta: flush_handlers` when downstream tasks depend on an immediate reload!

```yaml
- name: Deploy hardened OpenSSH drop-in with pre-flight validation
  ansible.builtin.template:
    src: 99-nexus-hardening.conf.j2
    dest: /etc/ssh/sshd_config.d/01-nexus-hardening.conf
    owner: root
    group: root
    mode: "0644"
    validate: "/usr/sbin/sshd -t -f %s"
  notify: Reload ssh

# Inside handlers/main.yml:
- name: Reload ssh
  ansible.builtin.systemd_service:
    name: ssh
    state: reloaded
```

> **Production Warning:** Avoid `ansible.builtin.shell` / `command` whenever a native idempotent module exists (`apt`, `template`, `lineinfile`, `systemd_service`, `user`). When unavoidable, set `changed_when:` and `failed_when:` explicitly so drift reporting stays truthful!
