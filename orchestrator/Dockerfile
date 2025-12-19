FROM python:3.12-slim

WORKDIR /orchestrator

# Устанавливаем docker-compose и bash
RUN apt-get update && apt-get install -y \
    docker-compose \
    bash \
    && rm -rf /var/lib/apt/lists/*

COPY orchestrator.py /orchestrator/

CMD ["python", "orchestrator.py"]
