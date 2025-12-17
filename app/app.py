from flask import Flask, Response, request
from prometheus_client import Counter, Gauge, Histogram, generate_latest
import psutil
import time

app = Flask(__name__)

# Metrics
REQUEST_COUNT = Counter(
    "app_request_count", "Total app requests", ["endpoint", "method", "status"]
)
CPU_USAGE = Gauge("app_cpu_usage_percent", "CPU usage percentage")
MEMORY_USAGE = Gauge("app_memory_usage_percent", "Memory usage percentage")
RESPONSE_TIME = Histogram("app_response_time_seconds", "Request response time in seconds", ["endpoint"])

@app.before_request
def start_timer():
    request.start_time = time.time()

@app.after_request
def record_metrics(response):
    resp_time = time.time() - request.start_time
    RESPONSE_TIME.labels(endpoint=request.path).observe(resp_time)
    REQUEST_COUNT.labels(endpoint=request.path, method=request.method, status=response.status_code).inc()
    CPU_USAGE.set(psutil.cpu_percent())
    MEMORY_USAGE.set(psutil.virtual_memory().percent)
    return response

@app.route('/')
def home():
    return "Hello! Metrics are being tracked."

@app.route('/metrics')
def metrics():
    return Response(generate_latest(), mimetype='text/plain')

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)
