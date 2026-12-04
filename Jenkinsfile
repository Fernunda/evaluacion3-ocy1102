pipeline {
    agent any
    stages {
        stage('Build') {
            steps {
                sh 'docker build -t miapp:latest .'
            }
        }
        stage('Test') {
            steps {
                sh 'docker run --rm miapp:latest sh -c "pip install -q bandit && bandit -r /app || true"'
            }
        }
        stage('Deploy') {
            steps {
                sh 'docker rm -f app || true'
                sh 'docker run -d --name app --network cicd -p 5000:5000 miapp:latest'
            }
        }
    }
}
