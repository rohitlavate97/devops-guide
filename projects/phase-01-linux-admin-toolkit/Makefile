SHELL := /usr/bin/env bash
.PHONY: lint test install help

PREFIX ?= /opt/nexus-toolkit
ETC_DIR ?= /etc/nexus-toolkit

help:
	@echo "Targets: lint, test, install (run install with sudo on Linux target)"

lint:
	@echo "Running bash -n syntax checks..."
	@for f in lib/*.sh bin/*.sh tests/*.sh; do bash -n "$$f" && echo "  OK: $$f"; done
	@if command -v shellcheck >/dev/null 2>&1; then \
		shellcheck -x lib/*.sh bin/*.sh tests/*.sh; \
	else \
		echo "  (shellcheck not installed — install via 'apt install shellcheck' on Linux lab)"; \
	fi

test: lint
	bash tests/test_toolkit.sh

install:
	@test "$$(id -u)" -eq 0 || (echo "Run install as root (sudo make install)" && exit 1)
	id nexusops >/dev/null 2>&1 || useradd --system --shell /usr/sbin/nologin --home-dir $(PREFIX) nexusops
	install -d -m 0750 -o root -g nexusops $(PREFIX) $(PREFIX)/bin $(PREFIX)/lib $(ETC_DIR) /var/lib/nexus-toolkit/diag /var/log/nexus-toolkit
	install -m 0750 -o root -g nexusops bin/*.sh $(PREFIX)/bin/
	install -m 0640 -o root -g nexusops lib/*.sh $(PREFIX)/lib/
	test -f $(ETC_DIR)/toolkit.conf || install -m 0640 -o root -g nexusops config/toolkit.conf.example $(ETC_DIR)/toolkit.conf
	test -f $(ETC_DIR)/thresholds.env || install -m 0640 -o root -g nexusops config/thresholds.env.example $(ETC_DIR)/thresholds.env
	install -m 0644 systemd/nexus-toolkit-health.service /etc/systemd/system/
	install -m 0644 systemd/nexus-toolkit-health.timer /etc/systemd/system/
	install -m 0644 logrotate/nexus-toolkit.logrotate /etc/logrotate.d/nexus-toolkit
	systemctl daemon-reload
	@echo "Installed to $(PREFIX). Run: sudo systemctl enable --now nexus-toolkit-health.timer"
