
pipeline {
    agent any

    environment {
        PYTHON = 'C:\\Users\\Nishank MN\\AppData\\Local\\Programs\\Python\\Python312\\python.exe'
    }

    stages {

        stage('Python Version') {
            steps {
                bat '"%PYTHON%" --version'
            }
        }

        stage('Install Dependencies') {
            steps {
                bat '"%PYTHON%" -m pip install -r requirements.txt'
            }
        }

        stage('Run Tests') {
            steps {
                bat '"%PYTHON%" manage.py test'
            }
        }

        stage('Django Configuration Check') {
            steps {
                bat '"%PYTHON%" manage.py check'
            }
        }

        stage('Build Docker Image') {
            steps {
                bat 'docker build -t django-devops-app .'
            }
        }
    }
}
