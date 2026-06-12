pipeline {
    agent any
    environment {
            // Replace with your actual Docker Hub username and repository name
            IMAGE_NAME    = 'flask-todo-app'
            IMAGE_TAG     = "${env.BUILD_NUMBER}"
        }

    stages {
        stage('Checkout') {
            steps {
                git clone "https://github.com/suyaibahmad10/python-to-do-app.git"
            }
        }

        stage('Build') {
            steps {
                sh 'cd python-to-do-app'
                sh 'echo Building...'
                sh 'docker build -t {env.IMAGE_NAME}:{env.IMAGE_TAG} .'
                sh 'docker tag {env.IMAGE_NAME}:{env.IMAGE_TAG} {env.IMAGE_NAME}:latest'
            }   
        }

        stage('Push to Docker Hub') {
            steps {
                // Securely binds your Jenkins credential ID to temporary variables
                withCredentials([usernamePassword(credentialsId: 'docker-hub-credentials', usernameVariable: 'DOCKER_USER', passwordVariable: 'DOCKER_PASS')]) {
                    sh "echo \$DOCKER_PASS | docker login -u \$DOCKER_USER --password-stdin"
                    sh "docker push ${REGISTRY_USER}/${IMAGE_NAME}:${IMAGE_TAG}"
                    sh "docker push ${REGISTRY_USER}/${IMAGE_NAME}:latest"
            }
        }
    }

    post {
        always {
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
