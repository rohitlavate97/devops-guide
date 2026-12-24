# Appendix B — Official Documentation and References

*(Verified and updated progressively per phase. Last checked: December 24, 2026.)*

## Phase 01 — Linux Administration & OS Fundamentals

- **Ubuntu 26.04 LTS (*Resolute Raccoon*) Release Notes:** https://documentation.ubuntu.com/ (Canonical official release docs — Kernel 7.0, `systemd` 259, OpenSSH 10.2p1, Chrony 4.8 default)
- **Ubuntu 24.04 LTS (*Noble Numbat*) Release Notes:** https://discourse.ubuntu.com/ (Kernel 6.8 GA, `systemd` 255.4, OpenSSH 9.6p1, `ssh.socket` activation)
- **Debian 13 (*Trixie*) Release Notes:** https://www.debian.org/releases/trixie/releasenotes
- **Red Hat Enterprise Linux 10 Documentation:** https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10
- **Alpine Linux Releases & Wiki:** https://alpinelinux.org/
- **Linux Kernel Documentation (EEVDF, `sched_ext`, cgroups v2, PSI):** https://docs.kernel.org/
- **`systemd` Manual Pages (`systemd.unit`, `systemd.service`, `systemd.exec`, `systemd.timer`, `journalctl`):** https://www.freedesktop.org/software/systemd/man/
- **OpenSSH Release Notes (9.8, 10.0, 10.2, 10.6):** https://www.openssh.com/releasenotes.html
- **GNU Bash Reference Manual (5.3):** https://www.gnu.org/software/bash/manual/
- **ShellCheck (Bash static analyzer):** https://www.shellcheck.net/
- **Filesystem Hierarchy Standard (FHS 3.0):** https://refspecs.linuxfoundation.org/FHS_3.0/fhs/index.html
- **Brendan Gregg — *USE Method* & *Linux Performance*:** https://www.brendangregg.com/usemethod.html
- **Java 25 LTS & Spring Boot 4.x Reference Docs:** https://docs.spring.io/spring-boot/
- **Python 3.14 Documentation & FastAPI Docs:** https://docs.python.org/3/ | https://fastapi.tiangolo.com/

## Phase 02 — Computer Networking & Reverse Proxies

- **NGINX Documentation (`http2`, `http3`, `ngx_http_upstream_module`, `ngx_http_proxy_module`):** https://nginx.org/en/docs/
- **NGINX Downloads & Branch Lifecycle (`1.30.x` stable; `1.28.x` EOL Apr 2026):** https://nginx.org/en/download.html | https://endoflife.date/nginx
- **OpenSSL 3.5 LTS Official Releases:** https://openssl-library.org/source/
- **Spring Boot 4.2 Forwarded Headers (`server.request.header.forwarded`):** https://docs.spring.io/spring-boot/how-to/webserver.html
- **`nftables` Wiki (Linux Netfilter):** https://wiki.nftables.org/
- **WireGuard Documentation:** https://www.wireguard.com/
- **RFC 8446 (TLS 1.3), RFC 9114 (HTTP/3), RFC 9113 (HTTP/2):** https://www.rfc-editor.org/
- **Wireshark & `tcpdump` Documentation:** https://www.wireshark.org/docs/ | https://www.tcpdump.org/manpages/tcpdump.1.html

## Phase 03 — Git, GitHub & Professional Workflows

- **Git Official Documentation (`git-scm.com`, Git 2.98.0 / 3.0 `BreakingChanges`):** https://git-scm.com/docs
- **GitHub Repository Rulesets Documentation:** https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets
- **GitHub Secret Scanning & Push Protection:** https://docs.github.com/en/code-security/secret-scanning
- **`actions/checkout` (v7 security hardening & Node 24):** https://github.com/actions/checkout
- **Conventional Commits 1.0.0:** https://www.conventionalcommits.org/en/v1.0.0/
- **Semantic Versioning 2.0.0:** https://semver.org/
- **DORA Research Program:** https://dora.dev/

## Phase 04 — Bash, Python & Infrastructure Automation

- **Astral `uv` Documentation:** https://docs.astral.sh/uv/
- **Astral `ruff` Documentation:** https://docs.astral.sh/ruff/
- **Python `tomllib`, `tarfile` (`filter="data"`), `subprocess` Docs:** https://docs.python.org/3/library/
- **GNU Bash Reference Manual (Parameter Expansion & Traps):** https://www.gnu.org/software/bash/manual/
- **PyYAML (`safe_load`):** https://pyyaml.org/wiki/PyYAMLDocumentation
- **HTTPX Documentation:** https://www.python-httpx.org/

## Phase 05 — Ansible & Configuration Management

- **Ansible Core & Collection Docs (`ansible-core 2.22`):** https://docs.ansible.com/
- **Amazon AWS Collection (`amazon.aws.aws_ec2`):** https://docs.ansible.com/ansible/latest/collections/amazon/aws/aws_ec2_inventory.html
- **Molecule & `ansible-lint`:** https://ansible.readthedocs.io/projects/molecule/ | https://ansible.readthedocs.io/projects/lint/

## Phase 06 — Build Automation & Application Testing

- **Apache Maven (`3.9.16` / `3.10.3` / `4.0-rc`):** https://maven.apache.org/guides/
- **Gradle (`9.9.4`):** https://docs.gradle.org/current/userguide/userguide.html
- **JUnit (`6.1.3`):** https://junit.org/junit5/docs/current/user-guide/ *(check `junit.org` for JUnit 6 docs)*
- **JaCoCo (`0.8.16`):** https://www.jacoco.org/jacoco/trunk/doc/
- **SonarQube Server (`2026.5 LTA` / `2026.6`):** https://docs.sonarsource.com/
- **Testcontainers:** https://testcontainers.com/

## Phase 07 — GitHub Actions CI/CD Engineering

- **GitHub Actions Documentation:** https://docs.github.com/en/actions
- **Security Hardening for GitHub Actions (OIDC, `pull_request_target`, SHA pinning):** https://docs.github.com/en/actions/security-for-github-actions
- **Core Actions (Dec 2026 majors):** `actions/checkout@v7`, `actions/setup-java@v6`, `actions/setup-python@v7`, `actions/setup-node@v7`, `actions/cache@v6`, `github/codeql-action@v4`, `actions/attest-build-provenance@v4`
- **AWS IAM OIDC Provider Setup:** https://docs.github.com/en/actions/security-for-github-actions/security-hardening-your-deployments/configuring-openid-connect-in-amazon-web-services

## Phase 08 — Jenkins Enterprise CI/CD

- **Jenkins Official Documentation & LTS `2.580.3` Changelog:** https://www.jenkins.io/doc/ | https://www.jenkins.io/changelog-stable/
- **Jenkins Java Support Policy (OpenJDK 21 / 25):** https://www.jenkins.io/doc/administration/requirements/java/
- **Jenkins Configuration as Code (JCasC):** https://plugins.jenkins.io/configuration-as-code/

## Phase 09 — Docker & Container Engineering

- **Docker Engine / BuildKit / Compose Spec:** https://docs.docker.com/
- **PostgreSQL 18 Official Image (`PGDATA` / `/var/lib/postgresql`):** https://hub.docker.com/_/postgres
- **Apache Kafka 4.2 Official Image (KRaft):** https://hub.docker.com/r/apache/kafka
- **Redis 8 & Valkey:** https://hub.docker.com/_/redis | https://valkey.io/
- **Trivy Container Scanner:** https://trivy.dev/

## Phase 10 — Terraform & Infrastructure as Code

- **Terraform S3 Backend (`use_lockfile`):** https://developer.hashicorp.com/terraform/language/backend/s3
- **Terraform AWS Provider v6 Upgrade Guide:** https://registry.terraform.io/providers/hashicorp/aws/latest/docs/guides/version-6-upgrade
- **OpenTofu Docs:** https://opentofu.org/docs/
- **Checkov IaC Scanner:** https://www.checkov.io/

## Phase 11 — AWS Cloud Engineering

- **AWS Well-Architected & IAM Docs (`validate-policy`, `PassRole`):** https://docs.aws.amazon.com/IAM/latest/UserGuide/
- **AWS VPC, ALB/NLB, RDS Multi-AZ, ECS/EKS, KMS & Secrets Manager:** https://docs.aws.amazon.com/

## Phase 12 — Kubernetes & Amazon EKS

- **Kubernetes `v1.38` Docs:** https://kubernetes.io/docs/
- **Amazon EKS `1.37` Lifecycle & Pod Identity:** https://docs.aws.amazon.com/eks/
- **Helm 4 Docs (Helm 3 security EOL Feb 10, 2027):** https://helm.sh/docs/
- **Kubernetes Gateway API & `ingress-nginx` Retirement Notice:** https://gateway-api.sigs.k8s.io/ | https://kubernetes.io/blog/

## Phase 13 — GitOps & Argo CD

- **Argo CD `v3.6.7` Docs & Releases:** https://argo-cd.readthedocs.io/ | https://github.com/argoproj/argo-cd/releases
- **Argo Rollouts & OpenGitOps Principles:** https://argo-rollouts.readthedocs.io/ | https://opengitops.dev/

## Phase 14 — Observability & SRE

- **Prometheus `v3.17.0` / Grafana `v13.4.1` / Loki `v3.7.11` / OpenTelemetry `v0.167.0`:** https://prometheus.io/docs/ | https://grafana.com/docs/ | https://opentelemetry.io/docs/
- **Google SRE Workbook (SLO Multi-Window Burn Rate):** https://sre.google/workbook/alerting-on-slos/

## Phase 15 — DevSecOps & Supply Chain Security

- **Trivy `v0.77.0` / Cosign `v3.1.7` / Kyverno `v1.20.0`:** https://trivy.dev/ | https://docs.sigstore.dev/ | https://kyverno.io/docs/
- **HashiCorp Vault `v2.2.3` / OpenBao `v2.7.4` / ESO:** https://developer.hashicorp.com/vault/docs | https://openbao.org/docs/ | https://external-secrets.io/

## Phase 16 — MLOps Training & Infrastructure

- **MLflow `v3.18.2` / Airflow `v3.4.1` / PyTorch `v2.16.0` / DVC `v3.67.1` / scikit-learn `v1.10.0`:** https://mlflow.org/docs/latest/ | https://airflow.apache.org/docs/ | https://pytorch.org/docs/ | https://dvc.org/doc | https://scikit-learn.org/

## Phase 17 — ML Model Serving & Drift Monitoring

- **KServe `v0.17` / BentoML / Evidently AI / FastAPI:** https://kserve.github.io/website/ | https://docs.bentoml.com/ | https://docs.evidentlyai.com/ | https://fastapi.tiangolo.com/
- **TorchServe Archive Notice (Aug 7, 2025):** https://github.com/pytorch/serve

## Phase 18 — LLMOps & Generative AI Infrastructure

- **vLLM `v0.35.0` / Ollama `v0.40.25` / LiteLLM `v1.108.35 LTS`:** https://docs.vllm.ai/ | https://ollama.com/ | https://docs.litellm.ai/

## Phase 19 — RAG Systems, AI Agents & AgentOps

- **Qdrant `v1.20.4` / pgvector `v1.0.0`:** https://qdrant.tech/documentation/ | https://github.com/pgvector/pgvector
- **LangGraph `1.3.6` / LangChain `v1.7.0` / Spring AI `2.1.1`:** https://langchain-ai.github.io/langgraph/ | https://docs.spring.io/spring-ai/reference/
- **Temporal `v1.33.0` / Langfuse `v4`:** https://docs.temporal.io/ | https://langfuse.com/docs

## Phase 20 — Enterprise Production Engineering & Final Capstone

- **AWS Well-Architected Framework & Disaster Recovery Guide:** https://docs.aws.amazon.com/wellarchitected/
- **Google SRE Books & Multi-Window Burn-Rate Alerting:** https://sre.google/books/ | https://sre.google/workbook/alerting-on-slos/
- **KEDA (Event-Driven Autoscaling):** https://keda.sh/docs/
- **OpenSearch / Elastic Stack Documentation:** https://opensearch.org/docs/latest/ | https://www.elastic.co/docs
- **FinOps Foundation Framework:** https://www.finops.org/framework/
- **Velero (Kubernetes Backup & Restore):** https://velero.io/docs/
