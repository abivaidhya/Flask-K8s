# Cloud-Native Flask App with Kubernetes

## Overview
I built a cloud-native microservices application using Docker and Kubernetes. The system includes a Flask API, Redis for caching, and PostgreSQL for persistent storage.

## Architecture
- Flask API (Python)
- Redis (cache layer)
- PostgreSQL (database)
- Kubernetes (orchestration)

## Features
- Containerized using Docker
- Kubernetes deployments and services
- ConfigMaps and Secrets for configuration
- Horizontal Pod Autoscaling
- Liveness and Readiness Probes
- Ingress for HTTP routing

## How to Run
```bash
minikube start
kubectl apply -f k8s/