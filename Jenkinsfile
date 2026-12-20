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

    stages {

        stage('Clone Repository') {
            steps {

                echo "Cloning repository..."

                deleteDir()

                git branch: 'main',
                    url: params.REPO_URL
            }
        }


        stage('Build Docker Image') {
            steps {

                echo "Building Docker image..."

                sh '''
                docker build --no-cache -t hybrid-cloud-app:latest .
                '''
            }
        }


        stage('Import Image into K3s') {
            steps {

                echo "Importing image into K3s..."

                sh '''
                docker save hybrid-cloud-app:latest -o hybrid-cloud-app.tar

                sudo k3s ctr images import hybrid-cloud-app.tar
                '''
            }
        }


        stage('Deploy to Kubernetes') {
            steps {

                script {

                    if (params.DEPLOYMENT_TYPE == 'private') {

                        echo "Deploying PRIVATE Kubernetes deployment"

                        sh '''
                        sudo k3s kubectl apply -f k8s/private/

                        sudo k3s kubectl rollout restart deployment hybrid-cloud

                        sudo k3s kubectl rollout status deployment hybrid-cloud
                        '''

                    } else {

                        echo "Deploying PUBLIC Kubernetes deployment"

                        sh '''
                        sudo k3s kubectl apply -f k8s/public/

                        sudo k3s kubectl rollout restart deployment hybrid-cloud

                        sudo k3s kubectl rollout status deployment hybrid-cloud
                        '''
                    }
                }
            }
        }


        stage('Verify Deployment') {
            steps {

                echo "Checking Kubernetes resources..."

                sh '''
                sudo k3s kubectl get pods -o wide

                sudo k3s kubectl get svc

                sudo k3s kubectl get deployments
                '''
            }
        }

    }


    post {

        success {
            echo "Deployment completed successfully!"
            echo "Deployment Type: ${params.DEPLOYMENT_TYPE}"
        }

        failure {
            echo "Deployment failed!"
        }

    }

}