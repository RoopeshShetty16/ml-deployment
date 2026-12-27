# Grafana Dashboards: Quick-Start & Intuition Note

## 1. The 30-Second Plain-English Summary

Grafana turns measurements from tools such as Prometheus into charts and dashboards.
It helps you understand service behavior without reading rows of raw numbers.

## 2. Real-World Analogy & Practical Example

- **Analogy:** A car's dashboard displays information gathered by its sensors.
- **Example:** A dashboard charts the API's request rate and error rate using data stored in Prometheus.

## 3. Prerequisites (Only What I Actually Need)

- **Metrics:** Measurements such as request counts and response times are the raw data.
- **Prometheus:** A running Prometheus server supplies the measurements.
- **Time range:** Charts show data over a selected period, such as the last hour.

## 4. Core Mechanics (How It Works Step-by-Step)

- The API exposes metrics; Prometheus collects and stores them.
- Grafana connects to Prometheus as a **data source** (where it reads data).
- A query asks for a measurement over time.
- A panel displays the result; a dashboard groups panels together.

## 5. Minimal Working Example

With Grafana and Prometheus already running and Prometheus configured as a Grafana data source:

1. Open Grafana and select **Explore**, then select the Prometheus data source.
2. Run this Prometheus query:

   ```promql
   up
   ```

3. Check that results appear: `1` means a scrape target responded and `0` means it did not.

This checks scrape targets; it does not prove that the house model returns correct predictions.

## 6. Common Beginner Mistakes & Gotchas

- **No data source:** Add Prometheus in Grafana before running the query.
- **Wrong URL:** `localhost` is relative to Grafana's own VM or container; use an address Grafana can reach.
- **Empty graph:** Check the selected time range and whether Prometheus is scraping a target.
- **Healthy scrape mistaken for healthy predictions:** Also check API errors and send real prediction requests.

## 7. Going Deeper (Next Steps)

1. Add panels for request rate, error rate and response time.
2. Create alerts for sustained errors or slow responses.
3. Save dashboard definitions in version control for repeatable setup.
