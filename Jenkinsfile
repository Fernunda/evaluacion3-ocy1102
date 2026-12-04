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
        stage('Security Test - ZAP') {
            steps {
                sh 'sleep 5'
                sh 'docker rm -f zap || true'
                sh 'docker volume rm -f zapwrk || true'
                sh 'docker volume create zapwrk'
                sh 'docker run --name zap -u root --network cicd -v zapwrk:/zap/wrk:rw ghcr.io/zaproxy/zaproxy:stable zap-full-scan.py -t "http://app:5000/?input=test" -r reporte-zap.html -T 5 || true'
                sh 'docker cp zap:/zap/wrk/reporte-zap.html reporte-zap.html'
                sh 'docker rm -f zap'
                sh 'docker volume rm -f zapwrk || true'
                archiveArtifacts artifacts: 'reporte-zap.html'
            }
        }
    }
}
