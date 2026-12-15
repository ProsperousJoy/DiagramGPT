Model the following as a UML component diagram.

### Log Management
Logs from docker images are forwarded to **fluentd** log collector and stored in **influxdb**. One of **Grafana** dashboards is configured to display collected logs. Grafana is available through the **admin-panel**.
