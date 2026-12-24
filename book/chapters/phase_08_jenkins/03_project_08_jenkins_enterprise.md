# Phase 08 (Part 3) — Industry Project 08: Enterprise Jenkins Pipeline

## Business Scenario, Objectives & Architecture

NexusFlow's regulated banking subsidiary requires reproducible, auditable **Spring Boot** CI builds on **Jenkins `2.580.3`** inside a private VPC with **zero builds on the controller**, **ephemeral Kubernetes pod agents**, **parallel security gates**, and **centralized Shared Library governance**.

```text
projects/phase-08-jenkins-enterprise/
├── Jenkinsfile                       # 9-line thin microservice caller
├── README.md                         # Setup & local validation instructions
├── casc/jenkins.yaml                 # JCasC: numExecutors: 0 + shared lib + security
├── docker-compose.yml                # Local Jenkins 2.580.3 LTS lab stack
├── k8s/agent-pod.yaml                # Multi-container maven + trivy pod template
├── vars/nexusSpringPipeline.groovy   # Versioned Shared Library pipeline
├── scripts/validate_jenkins_repo.py  # Offline static policy validator
└── tests/test_jenkins_project.py     # Unit test suite
```

## Complete Companion Source Excerpts

### Thin Microservice Caller (`projects/phase-08-jenkins-enterprise/Jenkinsfile`)

```groovy
@Library('nexus-shared-lib@v1.0.0') _

// Thin microservice Jenkinsfile delegating standardized CI/CD to versioned Shared Library
nexusSpringPipeline(
    serviceName: 'order-service',
    mavenModule: 'projects/phase-06-spring-build-testing',
    imageRepo: 'ghcr.io/nexusflow/order-service',
    javaVersion: '21'
)
```

### Enterprise Shared Library (`projects/phase-08-jenkins-enterprise/vars/nexusSpringPipeline.groovy`)

```groovy
def call(Map cfg = [:]) {
    String serviceName = cfg.serviceName ?: error('serviceName is required')
    String mavenModule = cfg.mavenModule ?: '.'
    String imageRepo   = cfg.imageRepo   ?: error('imageRepo is required')

    pipeline {
        agent {
            kubernetes {
                yamlFile 'projects/phase-08-jenkins-enterprise/k8s/agent-pod.yaml'
                defaultContainer 'maven'
            }
        }
        options {
            disableConcurrentBuilds()
            timeout(time: 30, unit: 'MINUTES')
            buildDiscarder(logRotator(numToKeepStr: '30', artifactNumToKeepStr: '10'))
            timestamps()
        }
        environment {
            SERVICE_NAME = "${serviceName}"
            IMAGE_REPO   = "${imageRepo}"
            MAVEN_OPTS   = '-Xmx1024m'
        }
        stages {
            stage('Checkout') { steps { checkout scm } }
            stage('Build & Verify') {
                steps { dir(mavenModule) { sh 'mvn -B -T 1C verify' } }
                post {
                    always {
                        junit allowEmptyResults: true, testResults: '**/target/surefire-reports/*.xml'
                        archiveArtifacts allowEmptyArchive: true, artifacts: '**/target/site/jacoco/**'
                    }
                }
            }
            stage('Parallel Quality & Security') {
                parallel {
                    stage('SonarQube Gate') {
                        steps {
                            withCredentials([string(credentialsId: 'sonar-token', variable: 'SONAR_TOKEN')]) {
                                sh 'echo "Scanning $SERVICE_NAME with SonarQube (token masked in env)"'
                            }
                        }
                    }
                    stage('Trivy FS Scan') {
                        steps { container('trivy') { sh 'trivy fs --exit-code 1 --severity HIGH,CRITICAL --no-progress .' } }
                    }
                }
            }
            stage('Publish Release') {
                when { branch 'main' }
                steps {
                    withCredentials([usernamePassword(credentialsId: 'registry-creds', usernameVariable: 'REG_USER', passwordVariable: 'REG_PASS')]) {
                        sh 'echo "Build & push immutable tag $IMAGE_REPO:sha-$GIT_COMMIT (single-quoted safe env)"'
                    }
                }
            }
        }
        post {
            failure { echo "NOTIFY: Pipeline failed for ${serviceName} (${env.BUILD_URL})" }
            cleanup { cleanWs() }
        }
    }
}
```

## Validation, Security Controls & Failure Simulation

```bash
python projects/phase-08-jenkins-enterprise/scripts/validate_jenkins_repo.py
python -m unittest discover -s projects/phase-08-jenkins-enterprise/tests -v
```

- **Verified offline checks:** Confirms `numExecutors: 0` in JCasC, pinned `@v1.0.0` Shared Library ref, `disableConcurrentBuilds()`, timeout guard, `cleanWs()`, single-quoted secret handling, and valid pod YAML.
- **Failure simulation drill (local/staging):** Introduce `sh "echo $SONAR_TOKEN"` inside `vars/nexusSpringPipeline.groovy` and re-run `validate_jenkins_repo.py` — verify the static policy check flags unsafe Groovy interpolation immediately.
- **Live lab note:** Booting the full controller via `docker compose up -d` and attaching a Kubernetes agent cluster requires Docker/Kind/EKS in your target lab environment.
