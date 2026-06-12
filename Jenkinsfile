pipeline {
    agent any

    // Add this tools block to manage the Docker installation path automatically
    tools {
        dockerTool 'latest' 
    }
    
    environment {
        // Corrected: Added REGISTRY_USER variable for the push stage
        REGISTRY_USER = 'suyaibahmad10' 
        IMAGE_NAME    = 'flask-todo-app'
        IMAGE_TAG     = "${env.BUILD_NUMBER}"
    }

    stages {
        stage('Checkout') {
            steps {
                // FIXED: Used the correct Jenkins pipeline native git command
                git 'https://github.com/suyaibahmad10/python-to-do-app.git'
            }
        }

        stage('Build') {
            steps {
                echo 'Building...'
                // FIXED: Corrected variable interpolation with $ and wrapped execution to keep directory context
                sh "docker build -t ${REGISTRY_USER}/${IMAGE_NAME}:${IMAGE_TAG} ."
                sh "docker tag ${REGISTRY_USER}/${IMAGE_NAME}:${IMAGE_TAG} ${REGISTRY_USER}/${IMAGE_NAME}:latest"
            }   
        }

        stage('Push to Docker Hub') {
            steps {
                withCredentials([usernamePassword(credentialsId: 'docker-hub-credentials', usernameVariable: 'DOCKER_USER', passwordVariable: 'DOCKER_PASS')]) {
                    sh "echo \$DOCKER_PASS | docker login -u \$DOCKER_USER --password-stdin"
                    sh "docker push ${REGISTRY_USER}/${IMAGE_NAME}:${IMAGE_TAG}"
                    sh "docker push ${REGISTRY_USER}/${IMAGE_NAME}:latest"
                } // FIXED: Added missing closing bracket for withCredentials
            }
        } // FIXED: Added missing closing bracket for stage
    }

    post {
        always {
            // Cleans up local authentication tokens from the build agent
            sh "docker logout"
            junit allowEmptyResults: true, testResults: '**/target/surefire-reports/*.xml'
        }
        success {
            echo 'Pipeline succeeded.'
        }
        failure {
            echo 'Pipeline failed.'
        }
    }
}
