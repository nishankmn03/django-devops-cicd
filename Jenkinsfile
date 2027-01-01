pipeline {
    agent any

    stages {

        stage('Python Version') {
            steps {
                bat '"C:\\Users\\Nishank MN\\AppData\\Local\\Programs\\Python\\Python312\\python.exe" --version'
            }
        }

        stage('Install Dependencies') {
            steps {
                bat '"C:\\Users\\Nishank MN\\AppData\\Local\\Programs\\Python\\Python312\\python.exe" -m pip install -r requirements.txt'
            }
        }

        stage('Run Tests') {
            steps {
                bat '"C:\\Users\\Nishank MN\\AppData\\Local\\Programs\\Python\\Python312\\python.exe" manage.py test'
            }
        }

        stage('Django Configuration Check') {
            steps {
                bat '"C:\\Users\\Nishank MN\\AppData\\Local\\Programs\\Python\\Python312\\python.exe" manage.py check'
            }
        }

        stage('Build Docker Image') {
            steps {
                bat 'docker build -t django-devops-app .'
            }
        }
    }
}