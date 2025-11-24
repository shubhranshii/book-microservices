#!/bin/bash

# Create project root
mkdir -p book-microservices
cd book-microservices || exit

echo "Creating folder structure..."

# catalog-service structure
mkdir -p catalog-service/app
touch catalog-service/app/__init__.py
touch catalog-service/app/main.py
touch catalog-service/app/database.py
touch catalog-service/app/models.py
touch catalog-service/app/schemas.py
touch catalog-service/requirements.txt
touch catalog-service/Dockerfile

# search-service structure
mkdir -p search-service/app
touch search-service/app/__init__.py
touch search-service/app/main.py
touch search-service/requirements.txt
touch search-service/Dockerfile

# docker-compose file
touch docker-compose.yml

# Kubernetes manifests
mkdir -p k8s
touch k8s/namespace.yaml
touch k8s/catalog-deployment.yaml
touch k8s/catalog-service.yaml
touch k8s/search-deployment.yaml
touch k8s/search-service.yaml

# GitHub Actions
mkdir -p .github/workflows
touch .github/workflows/ci-cd.yml

echo "Project structure created successfully!"
