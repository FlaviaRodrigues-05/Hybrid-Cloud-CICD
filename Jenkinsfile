pipeline {
    agent {
        label 'ec2-agent'
    }

    parameters {
        string(name: 'REPO_URL', defaultValue: '', description: 'GitHub Repository URL')
        choice(name: 'DEPLOYMENT_TYPE', choices: ['private', 'public'], description: 'Deployment Type')
    }
    stages {

        stage('Clone') {
            steps {
                 git url: params.REPO_URL, branch: 'main'            }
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
        stage('Build Docker Image') {
             step {
                     sh '''
                     sudo docker build -t hybrid-cloud-app:latest .
                     sudo docker save hybrid-cloud-app:latest -o hybrid-cloud-app.tar
                     sudo k3s ctr images import hybrid-cloud-app.tar
                     rm hybrid-cloud-app.tar
                     '''
                 }
        }
    }
}