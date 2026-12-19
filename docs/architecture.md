# Architecture

## Goal
Collect Swedish job ads from the public JobTech API, clean and enrich them,
and show skill and hiring trends through an API, a search and a dashboard.
Everything runs free on one laptop with Docker.

## Data flow

```
JobTech API (public, no key)
      |
      v
collector-rust            fetch pages, skip seen ads
      |
      v
Kafka: raw-ads  ------>  dead-letter topic (invalid ads)
      |                        ^
      v                        |
processor-python  --------------
      |   validate, normalise, dedup
      v
Kafka: clean-ads
      |
      v
Lakehouse (Parquet + Delta)   bronze -> silver -> gold
      |
      v
Spark + dbt                   gold tables, quality tests   (Airflow schedules)
      |
      v
AI enrichment                 skills extraction, embeddings
      |
      v
Postgres + pgvector
      |
      v
FastAPI (/v1)                 auth, rate limit, Redis cache
      |
      v
Streamlit dashboard
```

## Components

| Component | Language / tool | Job | Built on days |
| --- | --- | --- | --- |
| collector-rust | Rust | Fetch ads from JobTech, publish to `raw-ads` | 6-16 |
| Kafka (Redpanda) | Docker | Message bus: `raw-ads`, `clean-ads`, dead-letter topic | 3-4, 12-13 |
| processor-python | Python | Validate, normalise, dedup, publish to `clean-ads` | 17-22 |
| Lakehouse | Parquet + Delta | Store raw and clean ads in bronze/silver/gold | 23-26 |
| Airflow | Python | Schedule daily batch jobs | 27-28, 33 |
| Spark + dbt | SQL / PySpark | Build gold tables and run quality tests | 29-34 |
| AI enrichment | Python + Ollama | Extract skills, make embeddings | 35-46 |
| Postgres + pgvector | Docker | Serve data and vector search | 41-46 |
| API | FastAPI | Trends, search, CV match | 47-53 |
| Dashboard | Streamlit | Charts and search UI | 59-61 |

## Ad fields

We keep 14 of the about 40 fields that JobTech returns. Nested objects are flattened
(`employer.name` becomes `employer_name`). The Avro schema is in `schemas/ad.avsc`.

| Field | Type | Required | Example | Why we keep it |
| --- | --- | --- | --- | --- |
| id | string | yes | "30412345" | Unique key, for dedup |
| headline | string | yes | "Senior Data Engineer" | Title, for search |
| description | string or null | no | "Vi söker en senior..." | Full text, for AI skill extraction |
| employer_name | string or null | no | "Agile Resources AB" | Employer trends |
| occupation | string or null | no | "Mjukvaruutvecklare" | Occupation trends |
| occupation_field | string or null | no | "Data/IT" | Group ads by field |
| employment_type | string or null | no | "Vanlig anställning" | Permanent vs temporary |
| municipality | string or null | no | "Malmö" | City trends |
| region | string or null | no | "Skåne län" | Region trends |
| publication_date | string (ISO 8601) | yes | "2026-12-11T11:58:36" | Trends over time |
| application_deadline | string or null | no | "2027-01-10T23:59:59" | Is the ad still open |
| webpage_url | string or null | no | "https://arbetsformedlingen.se/..." | Link to the original ad |
| removed | boolean | yes | false | Ad was taken down |
| fetched_at | long (timestamp-millis) | yes | 1797676716000 | When the collector got it (set by us) |

Note: `must_have.skills` is empty in most ads, so skills are extracted by AI later (days 35-39).
