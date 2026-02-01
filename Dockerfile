FROM python:3.9-slim
WORKDIR /app
RUN apt-get update && apt-get install -y python3-tk x11-apps && rm -rf /var/lib/apt/lists/*
COPY . .
CMD ["python", "main.py"]