# **Python App Monitoring with Prometheus & Grafana**

This project demonstrates a **fully containerized Python web application** monitored with **Prometheus** and visualized using **Grafana**.
It tracks **CPU usage, memory usage, request counts, and response times** with live dashboards.

---

## **Folder Structure**

```
grafana-prometheus-demo/
│
├─ docker-compose.yml       # Docker Compose setup for all services
├─ prometheus.yml           # Prometheus configuration
├─ app/
│   ├─ Dockerfile           # Dockerfile for Python app
│   └─ app.py               # Python web application with Prometheus metrics
```

---

## **Features**

* Tracks Python app metrics:

  * CPU usage
  * Memory usage
  * Request count by endpoint, method, status
  * Response time histogram
* Metrics exposed on `/metrics` endpoint
* Fully containerized using Docker Compose
* Grafana dashboard with:

  * CPU & Memory usage gauges
  * Requests per endpoint chart
  * Response time histogram
* Easy to start/stop all services

---

## **Requirements**

* [Docker](https://www.docker.com/)
* [Docker Compose](https://docs.docker.com/compose/)

---

## **Setup & Run**

1. Clone the repository:

```bash
git clone <repo-url>
cd grafana-prometheus-demo
```

2. Build and start all services:

```bash
docker-compose up --build -d
```

3. Open services in your browser:

* **Python app:** [http://localhost:5000](http://localhost:5000)
* **Prometheus:** [http://localhost:9090](http://localhost:9090)
* **Grafana:** [http://localhost:3000](http://localhost:3000)

  * Login: `admin` / `admin`

---

## **Grafana Dashboard Setup**

1. Add Prometheus as a data source:

   * URL: `http://prometheus:9090`

2. Create panels for:

   * **CPU usage:** `app_cpu_usage_percent`
   * **Memory usage:** `app_memory_usage_percent`
   * **Requests per endpoint:** `app_request_count` (use labels)
   * **Response time histogram:** `app_response_time_seconds`

3. Optional: Configure alerts for CPU, memory, or request anomalies.

---

## **Python App Metrics**

* **Endpoint:** `/metrics` (scraped by Prometheus)
* **Metrics Exposed:**

  * `app_cpu_usage_percent` (Gauge)
  * `app_memory_usage_percent` (Gauge)
  * `app_request_count` (Counter with `endpoint`, `method`, `status` labels)
  * `app_response_time_seconds` (Histogram per endpoint)

---

## **Stop Services**

```bash
docker-compose down
```

---

## **Notes**

* All services run in containers and communicate via Docker networking.
* You can hit `http://localhost:5000/` multiple times to simulate traffic and see live updates in Grafana.
* This setup is ideal for learning Prometheus & Grafana integration with Python apps or building small monitoring demos.

---

