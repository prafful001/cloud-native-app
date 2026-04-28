# Cloud Native DevOps Pipeline

A cloud native Python Flask application deployed on AWS using Docker and CI/CD.

## Architecture
GitHub → GitHub Actions → Docker → AWS ECR → AWS ECS

## Features
- Python Flask REST API
- Docker containerization
- Automated CI/CD via GitHub Actions
- AWS ECR for container registry
- Unit tested with pytest

## Tech Stack
- Python Flask
- Docker
- AWS ECR
- GitHub Actions (CI/CD)

## API Endpoints

### Health Check
GET /health
{"status": "healthy", "service": "cloud-native-app"}

### Get Users
GET /users
{"users": ["Alice", "Bob", "Charlie"]}

### Home
GET /
{"message": "Welcome to Cloud Native App!", "version": "1.0.0"}

## How to Run Locally
pip install -r requirements.txt
python app.py

## How to Run with Docker
docker build -t cloud-native-app .
docker run -p 5000:5000 cloud-native-app

## How to Run Tests
pytest tests/ -v