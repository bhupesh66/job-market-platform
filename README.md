<<<<<<< HEAD
# Job Market Intelligence Platform

Collects Swedish job ads, turns them into structured data with AI, and serves trends, search and CV matching.

Status: week 1 (setup and Python exercises).

## Plan
The day-by-day plan is docs/daily-plan.md (76 days, 13 Dec 2026 to 13 Mar 2027). The big-picture roadmap is in docs/Job Market Intelligence Platform Roadmap.pdf.

## Structure
- services/collector-rust: Rust collector (JobTech API to Kafka)
- services/processor-python: Python processor (validate, clean, detect changes)
- services/enrichment: AI extraction and embeddings
- services/api: FastAPI endpoints
- dashboard: Streamlit UI
- pipelines/airflow, pipelines/dbt: orchestration and transformations
- infra/helm: Kubernetes charts
- evals: labelled test sets and eval scripts
- docs: architecture diagram, decisions

## Run it
Not yet. This section grows as each part is built.
=======
# job-market-platform
>>>>>>> 23cbbdecc7cb054e183a9ce2084509fbca9fed17
