# Prometheus Metrics: Quick-Start & Intuition Note

## 1. The 30-Second Plain-English Summary

Prometheus collects numerical measurements over time, such as request counts and response times.
These measurements help you see whether a deployed service is busy or failing.

## 2. Real-World Analogy & Practical Example

- **Analogy:** A car dashboard records speed and fuel instead of requiring you to inspect the engine every second.
- **Example:** Prometheus regularly reads an API's `/metrics` page and stores the number of predictions served.

## 3. Prerequisites (Only What I Actually Need)

- **HTTP endpoint:** A URL where a service can return data.
- **Counter:** A number that goes up when an event happens.
- **Running service:** Metrics only describe activity the service records.

## 4. Core Mechanics (How It Works Step-by-Step)

- The application creates metrics and exposes them in Prometheus text format.
- Prometheus **scrapes** the endpoint: it repeatedly reads the measurements.
- Prometheus stores time-stamped values and can answer queries.
- Grafana can query those values and display charts.
- The current project must still add `/metrics` instrumentation; `/health` is not a metrics endpoint.

## 5. Minimal Working Example

In a Python environment with `prometheus-client` installed, save this as `metrics_demo.py`:

```python
from prometheus_client import Counter, start_http_server
import time

requests = Counter("demo_requests_total", "Example request count")
start_http_server(8001, addr="127.0.0.1")  # Expose demo metrics locally.

while True:
    requests.inc()  # Simulate one request per second.
    time.sleep(1)
```

Run `python metrics_demo.py`, then in another terminal run `curl http://127.0.0.1:8001/metrics`. Find `demo_requests_total`; stop the example with Ctrl+C. This demonstrates an endpoint, not a full Prometheus server or real API instrumentation.

## 6. Common Beginner Mistakes & Gotchas

- **Expecting `/health` to contain metrics:** Add a separate `/metrics` endpoint.
- **Scrape target points to the wrong machine:** `localhost` means the Prometheus process's own network environment.
- **Counter never changes:** Instrument the actual request path, not an unrelated demo counter.
- **Too many labels:** Avoid unique values such as individual request IDs; they create excessive time series.

## 7. Going Deeper (Next Steps)

1. Add request count, error count and latency measurements to the API.
2. Learn rates and percentiles (for example, latency experienced by 95% of requests).
3. Configure scrape targets, retention and alerts for sustained problems.
