pipeline {
    agent any

    stages {
        stage('Clone') {
            steps {
                checkout scm
            }
        }

        stage('Build Docker Image') {
            steps {
                bat 'docker build -t hybrid-cloud-app .'
            }
        }

        stage('Done') {
            steps {
                echo 'Build completed successfully!'
            }
        }
    }
}