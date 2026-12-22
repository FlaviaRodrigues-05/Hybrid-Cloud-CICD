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
        IMAGE_NAME = "hybrid-cloud-app"
        IMAGE_TAG = "${BUILD_NUMBER}"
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
                sh '''
                test -f Dockerfile || { echo "Dockerfile missing"; exit 1; }
                test -f k8s/${DEPLOYMENT_TYPE}/deployment.yaml || { echo "deployment.yaml missing"; exit 1; }
                test -f k8s/${DEPLOYMENT_TYPE}/service.yaml || { echo "service.yaml missing"; exit 1; }
                '''
            }
        }

        stage('Build Docker Image') {
            steps {
                sh '''
                docker build --no-cache -t ${IMAGE_NAME}:${IMAGE_TAG} .
                '''
            }
        }

        stage('Import Image into K3s') {
            steps {
                sh '''
                docker save ${IMAGE_NAME}:${IMAGE_TAG} -o image.tar
                sudo k3s ctr images import image.tar
                rm image.tar
                '''
            }
        }

        stage('Update Deployment Image') {
            steps {
                sh '''
                sed -i "s|image:.*|image: ${IMAGE_NAME}:${IMAGE_TAG}|g" k8s/${DEPLOYMENT_TYPE}/deployment.yaml
                '''
            }
        }

        stage('Deploy to Kubernetes') {
            steps {
                sh '''
                sudo k3s kubectl apply -f k8s/${DEPLOYMENT_TYPE}/

                DEPLOYMENT=$(grep "^  name:" k8s/${DEPLOYMENT_TYPE}/deployment.yaml | head -1 | awk '{print $2}')

                echo "Deployment: $DEPLOYMENT"

                sudo k3s kubectl rollout status deployment/$DEPLOYMENT --timeout=120s
                '''
            }
        }

        stage('Verify Deployment') {
            steps {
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