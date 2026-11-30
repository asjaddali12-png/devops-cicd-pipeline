# Enterprise CI/CD Engineering Platform

A hands-on DevOps portfolio project demonstrating automated application validation, Docker image building, and continuous integration using GitHub Actions.

## Project Overview

This project demonstrates how to build and automate a delivery pipeline for a Python Flask application.

The goal is to establish a foundation for secure, repeatable, and reliable software delivery using modern DevOps practices.

## Architecture

```text
Developer
   |
   v
GitHub Repository
   |
   v
GitHub Actions
   |
   v
Install Dependencies
   |
   v
Python Validation
   |
   v
Docker Image Build
   |
   v
Pipeline Result
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Flask | Web application framework |
| Docker | Application containerization |
| GitHub Actions | CI/CD automation |
| GitHub | Source control and collaboration |

## Current Features

- Python Flask application
- Application welcome endpoint
- Health-check endpoint
- Automated dependency installation
- Python syntax validation
- Docker image build
- GitHub Actions workflow triggered by pushes and pull requests
- Dedicated test directory

## Application Endpoints

| Endpoint | Description |
|---|---|
| `/` | Returns the application welcome message |
| `/health` | Returns the application health-check response |

## Repository Structure

```text
devops-cicd-pipeline/
│
├── .github/
│   └── workflows/
│
├── tests/
│
├── Dockerfile
├── app.py
├── requirements.txt
└── README.md
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/asjaddali12-png/devops-cicd-pipeline.git
```

### 2. Navigate into the project

```bash
cd devops-cicd-pipeline
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python app.py
```

### 5. Open the application

Visit:

- http://127.0.0.1:5000/
- http://127.0.0.1:5000/health

## CI/CD Workflow

The current GitHub Actions pipeline automates:

1. Dependency installation
2. Python syntax validation
3. Docker image building
4. Workflow execution on pushes and pull requests

## Planned Enhancements

The following capabilities are planned for future development:

- Automated unit and integration testing
- Docker image vulnerability scanning
- Container image publishing
- Terraform infrastructure automation
- Kubernetes deployment manifests
- AWS deployment using GitHub Actions OIDC
- Deployment health checks and rollback automation
- Monitoring and observability

## Project Purpose

This repository is a personal DevOps engineering portfolio demonstration designed to showcase practical skills in application delivery, containerization, CI/CD automation, and cloud-native engineering.

All configurations and examples are intended for learning and demonstration purposes.

## Author

DevOps Engineering Portfolio
