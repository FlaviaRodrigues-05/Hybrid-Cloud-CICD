pipeline {
    agent {
        label 'ec2-agent'
    }

    stages {

        stage('Clone') {
            steps {
                checkout scm
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'sudo docker build -t hybrid-cloud-app:latest .'
            }
        }

        stage('Deploy to Kubernetes') {
            steps {
                sh '''
                sudo kubectl apply -f k8s/
                sudo kubectl rollout restart deployment hybrid-cloud
                '''
            }
        }

        stage('Verify Deployment') {
            steps {
                sh '''
                sudo kubectl get pods
                sudo kubectl get svc
                '''
            }
        }

        stage('Done') {
            steps {
                echo 'Build and deployment completed successfully!'
            }
        }
    }
}
