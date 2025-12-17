FROM python:3.11-slim

WORKDIR /app

COPY app.py .

# Install dependencies
RUN pip install flask prometheus_client psutil

EXPOSE 5000

CMD ["python", "app.py"]
