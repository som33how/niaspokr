FROM docker:24.0.5

# Устанавливаем bash и git
RUN apk add --no-cache bash git curl

# Скачиваем бинарь docker-compose v1.29.2 (самый совместимый)
RUN curl -L "https://github.com/docker/compose/releases/download/1.29.2/docker-compose-$(uname -s)-$(uname -m)" \
    -o /usr/local/bin/docker-compose \
    && chmod +x /usr/local/bin/docker-compose

WORKDIR /workspace

COPY docker-compose.yml /workspace/
COPY frontend /workspace/frontend
COPY backend /workspace/backend
COPY orchestrator /workspace/orchestrator
COPY test_app /workspace/test_app
COPY ci/ci-script.sh /workspace/ci-script.sh
RUN chmod +x /workspace/ci-script.sh

CMD ["/workspace/ci-script.sh"]