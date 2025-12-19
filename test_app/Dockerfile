FROM python:3.12-slim

WORKDIR /app

# Устанавливаем Flask
RUN pip install --no-cache-dir Flask

# Копируем приложение
COPY app.py /app

EXPOSE 8000

CMD ["python", "app.py"]
