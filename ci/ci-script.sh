#!/bin/bash
set -e

echo "=== BUILD IMAGES ==="
docker build -t frontend:latest ./frontend
docker build -t backend:latest ./backend
docker build -t orchestrator:latest ./orchestrator

echo "=== RUN SIMPLE TEST ==="
docker run -d --name backend_test -p 5000:5000 backend:latest
sleep 5
curl -f http://localhost:5000/status
docker rm -f backend_test

echo "=== DEPLOY STACK ==="
docker swarm init || echo "Swarm already initialized"
docker stack deploy -c docker-compose.yml test_env
