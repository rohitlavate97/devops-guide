# NexusFlow Enterprise Jenkins CI/CD — Phase 08 Project

Targets **Jenkins LTS `2.580.3`** (OpenJDK 21 / 25): Declarative Shared Library (`vars/nexusSpringPipeline.groovy`), pinned `Jenkinsfile`, **JCasC** (`numExecutors: 0` + RBAC), non-root ephemeral **Kubernetes Pod Agent** (`k8s/agent-pod.yaml`), Compose lab, and static validator.

```bash
python scripts/validate_jenkins_repo.py
python -m unittest discover -s tests -v
```
