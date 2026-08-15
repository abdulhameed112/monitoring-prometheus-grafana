# Complete Monitoring & Alerting
By Abdul Hameed Ansari Mohammed — Site Reliability Engineer | Cloud DevOps Engineer, Atlanta, GA.
## Stack
Prometheus, Grafana, Alertmanager
## How it flows
Metrics -> Prometheus -> Grafana -> Alerts (Slack)
## Run / validate
```bash
docker compose config
```
## Notes
Production patterns: least-privilege IAM, pinned versions, health checks, rollback by reverting Git.
