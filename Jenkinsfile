pipeline {

    agent any

    parameters {

        string(
            name: 'REPO_URL',
            defaultValue: 'https://github.com/FlaviaRodrigues-05/Hybrid-Cloud-CICD.git',
            description: 'GitHub Repository URL'
        )

        choice(
            name: 'DEPLOYMENT_TYPE',
            choices: ['public', 'private'],
            description: 'Choose Kubernetes deployment type'
        )
    }

    environment {
        IMAGE_NAME = "hybrid-cloud-app:${BUILD_NUMBER}"
    }

    stages {

        stage('Clone Repository') {
            steps {
                echo "Cloning repository..."

                deleteDir()

                git branch: 'main',
                    url: params.REPO_URL
            }
        }

        stage('Validate Repository') {
            steps {
                echo "Validating repository structure..."

                sh '''
                test -f Dockerfile || { echo "ERROR: Dockerfile not found"; exit 1; }

                test -d k8s/public || { echo "ERROR: k8s/public directory missing"; exit 1; }

                test -d k8s/private || { echo "ERROR: k8s/private directory missing"; exit 1; }

                test -f k8s/${DEPLOYMENT_TYPE}/deployment.yaml || { echo "ERROR: deployment.yaml missing"; exit 1; }

                test -f k8s/${DEPLOYMENT_TYPE}/service.yaml || { echo "ERROR: service.yaml missing"; exit 1; }
                '''
            }
        }

        stage('Build Docker Image') {
            steps {
                echo "Building Docker image..."

                sh '''
                docker build --no-cache -t ${IMAGE_NAME} .
                '''
            }
        }

        stage('Import Image into K3s') {
            steps {
                echo "Importing image into K3s..."

                sh '''
                docker save ${IMAGE_NAME} -o image.tar
                sudo k3s ctr images import image.tar
                rm image.tar
                '''
            }
        }

        stage('Deploy to Kubernetes') {
            steps {
                echo "Deploying (${DEPLOYMENT_TYPE})..."

                sh '''
                sudo k3s kubectl apply -f k8s/${DEPLOYMENT_TYPE}/

                DEPLOYMENT=$(grep "name:" k8s/${DEPLOYMENT_TYPE}/deployment.yaml | head -1 | awk '{print $2}')

                echo "Detected Deployment: $DEPLOYMENT"

                sudo k3s kubectl rollout status deployment/$DEPLOYMENT --timeout=120s
                '''
            }
        }

        stage('Verify Deployment') {
            steps {
                echo "Verifying deployment..."

                sh '''
                echo "===== Deployments ====="
                sudo k3s kubectl get deployments

                echo ""
                echo "===== Pods ====="
                sudo k3s kubectl get pods -o wide

                echo ""
                echo "===== Services ====="
                sudo k3s kubectl get svc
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

        always {
            cleanWs()
        }
    }
}