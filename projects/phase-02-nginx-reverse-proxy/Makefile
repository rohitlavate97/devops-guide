.PHONY: test lint mock certs help

help:
	@echo "Targets: lint, test, mock, certs"

lint:
	python3 scripts/test_nginx_config.py

test:
	python3 scripts/test_nginx_config.py
	python3 -m unittest discover -s tests -v

mock:
	python3 scripts/mock_backends.py

certs:
	bash scripts/generate_dev_certs.sh api.nexusflow.example ./ssl
