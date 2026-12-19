pipeline {

    agent any

    parameters {
        string(
            name: 'REPO_URL',
            defaultValue: '',
            description: 'GitHub Repository URL'
        )

        choice(
            name: 'DEPLOYMENT_TYPE',
            choices: ['private', 'public'],
            description: 'Deployment Type'
        )
    }

    stages {

        stage('Clone') {
            steps {
                echo "Cloning repository..."

                checkout scm
            }
        }


        stage('Build Docker Image') {
            steps {
                echo "Building Docker image..."

                sh '''
                sudo docker build -t hybrid-cloud-app:latest .
                '''
            }
        }


        stage('Deploy to Kubernetes') {
            steps {
                echo "Deploying application..."

                sh '''
                sudo kubectl apply -f k8s/
                '''
            }
        }


        stage('Check Deployment') {
            steps {
                echo "Checking Kubernetes deployment..."

                sh '''
                sudo kubectl get pods
                sudo kubectl get svc
                '''
            }
        }

    }


    post {

        success {
            echo "Deployment completed successfully!"
        }

        failure {
            echo "Deployment failed!"
        }

    }
}