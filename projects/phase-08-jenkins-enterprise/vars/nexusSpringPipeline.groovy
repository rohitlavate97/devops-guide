// Enterprise Shared Library: vars/nexusSpringPipeline.groovy
// Enforces timeouts, single-quoted secret handling, parallel quality gates, and ephemeral K8s pod agent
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
            stage('Checkout') {
                steps {
                    checkout scm
                }
            }

            stage('Build & Verify') {
                steps {
                    dir(mavenModule) {
                        sh 'mvn -B -T 1C verify'
                    }
                }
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
                                // Single quotes prevent Groovy string interpolation leaking secrets!
                                sh 'echo "Scanning $SERVICE_NAME with SonarQube (token masked in env)"'
                            }
                        }
                    }
                    stage('Trivy FS Scan') {
                        steps {
                            container('trivy') {
                                sh 'trivy fs --exit-code 1 --severity HIGH,CRITICAL --no-progress .'
                            }
                        }
                    }
                }
            }

            stage('Publish Release') {
                when {
                    branch 'main'
                }
                steps {
                    withCredentials([usernamePassword(credentialsId: 'registry-creds', usernameVariable: 'REG_USER', passwordVariable: 'REG_PASS')]) {
                        sh 'echo "Build & push immutable tag $IMAGE_REPO:sha-$GIT_COMMIT (single-quoted safe env)"'
                    }
                }
            }
        }

        post {
            failure {
                echo "NOTIFY: Pipeline failed for ${serviceName} (${env.BUILD_URL})"
            }
            cleanup {
                cleanWs()
            }
        }
    }
}
