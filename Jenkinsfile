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
            choices: ['private', 'public'],
            description: 'Deployment Type'
        )
    }

    stages {

        stage('Clone Repository') {
            steps {

                echo "Cloning ${params.REPO_URL}"

                deleteDir()

                git branch: 'main',
                    url: params.REPO_URL
            }
        }


        stage('Build Docker Image') {

            steps {

                echo "Building Docker Image..."

                sh '''
                docker build -t hybrid-cloud-app:latest .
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

                echo "Deploying application..."

                sh '''
                kubectl apply -f k8s/

                kubectl rollout restart deployment hybrid-cloud

                kubectl rollout status deployment hybrid-cloud
                '''
            }
        }


        stage('Verify Deployment') {

            steps {

                echo "Checking deployment..."

                sh '''
                kubectl get pods

                kubectl get svc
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