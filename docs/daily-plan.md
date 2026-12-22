# Job Market Platform: Daily Plan

Start: Sunday 13 Dec 2026. End: Saturday 13 Mar 2027 (optional backend week 14 ends Saturday 20 Mar). 76 project days, about 4 hours a day. This file is the source of truth for what to do each day. (Copy of the Claude Doc "Job Market Platform: Daily Plan", exported 13 Dec 2026.)

## Architecture and flow

Every part runs free on your computer. The Azure free tier is an optional add-on in months 4 and 5.

Data path: JobTech API -> Python collector -> Kafka (raw-ads, clean-ads, dead letter topic) -> Python processor -> Lakehouse (Parquet + Delta, bronze/silver/gold) -> Spark + dbt (gold tables, quality tests) -> AI enrichment (extraction, embeddings) -> Postgres + pgvector -> FastAPI (async, auth, Redis rate limit and cache) -> Streamlit. Airflow schedules the batch jobs.

Platform: Docker, Kubernetes (kind) and Helm, GitHub Actions with an eval gate, Prometheus, Grafana and Alertmanager.

Flow of one ad: collector fetches it; new or changed? (no: skip); publish to raw-ads; valid? (no: dead letter topic); store clean ads in Delta; Airflow runs Spark and dbt; checks pass? (no: alert and rerun); AI adds skills and embeddings; Postgres; FastAPI; Streamlit.

Change on 22 Dec 2026, at my request: Rust replaced with Python everywhere. Dates and all other days are unchanged. An optional week 14 adds a Job Alerts backend.

## Backend topics by day

| Topic | Where you build it | Days |
| --- | --- | --- |
| Timeouts and retries with backoff | Collector HTTP calls; processor; AI extraction calls | 10, 20, 37 |
| Rate limiting (calling out) | Collector limiter for the JobTech API | 10 |
| Rate limiting (calling in) | FastAPI limit with Redis, 429 answers | 50 |
| Async | Async Kafka consumer; async API with a connection pool | 17, 49 |
| Idempotency | Skip seen ads; ad ID plus content hash | 14, 19 |
| Dead letter queue | Invalid ads go to a dead letter topic | 18 |
| Backpressure | Bounded queue in the processor | 20 |
| Graceful shutdown | Processor stops without losing messages | 20, 69 |
| Health checks | Collector, processor and API health endpoints; Kubernetes probes | 15, 20, 47, 67 |
| Pagination | Collector paging; API search results | 9, 48 |
| Authentication and roles | Users in Postgres, password hashing, JWT, user and admin roles | 50 |
| Database migrations | Alembic for the users and saved-searches tables | 50, 51 |
| Saved searches per user | CRUD endpoints in the API | 51 |
| Caching | Redis cache for hot endpoints; AI result cache by ad ID | 39, 51 |
| API versioning | Routes under /v1 | 51 |
| Circuit breaker | Add to day 49: stop calling the database or AI model after repeated failures, then retry later | 49 |
| Load balancing | Several API replicas behind a Service and Ingress; kill a pod | 69 |
| Observability | Metrics, Grafana dashboard, alerts, tracing | 62, 63, 64 |
| Background worker and outbox | Alert worker reads enriched ads; notification and event saved in one transaction | 77, 78 |
| Email and webhooks | Send with retries, delivery log, dead letters (MailHog in Compose) | 79 |
| Distributed tracing | OpenTelemetry and request IDs across API and worker | 80 |
| Security and data deletion | pip-audit, bandit, input checks, delete-my-data endpoint | 81 |
| Contract tests | API checked against its OpenAPI spec | 82 |
| Failure testing | Stop Kafka, take the API down, send bad data | 71 |

## AI topics by day

Each topic below is built inside the project, mostly on days 35 to 66.

| Topic | Where you build it | Days |
| --- | --- | --- |
| Structured extraction | Extraction service with schema-validated JSON output | 35, 37 |
| Prompt versioning | Prompts kept in versioned files | 38 |
| Labelled data and evals | 200 labelled ads, precision and recall per field, keyword baseline | 35, 36, 38 |
| Local vs hosted models | Ollama vs a free-tier hosted model: accuracy, speed, cost | 37, 39 |
| Provider config and fallback | Provider set in config; fall back to a second model | 37, 53 |
| Caching AI results | Cache extraction results by ad ID | 39 |
| Embeddings | Local embeddings stored in Postgres with pgvector | 41 |
| Chunking | Decide how to chunk ads | 42 |
| Vector search and index | Top results for a test ad; vector index | 42, 46 |
| Hybrid search and reranking | Full-text plus vector search with reciprocal rank fusion; open reranker | 43, 45 |
| Search evals | 50 test queries, recall and ranking quality | 44 |
| CV matching | Rank ads for a CV and explain matches only from the ad and CV text | 53 |
| Privacy | Strip personal data from CV text before any model call | 53 |
| Tools and MCP | Read-only tools exposed through a small MCP server | 54 |
| Agent loop | Hand-written loop: model call, tool call, result, answer, step limit | 55 |
| RAG, citations and memory | Answers cite ads; "I don't know"; remembers the chosen region | 56 |
| Guardrails | Validate tool arguments, keep tools read-only, 10 prompt-injection tests | 57 |
| Assistant evals and LLM judge | 40 test questions, 10 failure cases, judge checked against your labels | 58 |
| Streaming and feedback | Streamed answers; thumbs up or down that logs bad answers | 61 |
| AI tracing and cost | Trace AI calls and log cost | 64 |
| Eval gate | CI fails if extraction, search or assistant scores fall below thresholds | 66 |

## How to use this plan

Each day has one goal and a "done when" check. Java and Rust are removed: the two microservices are a Python collector and a Python processor. Learning AI is not scheduled here, because I do it in parallel. There is no interview prep block; the plan is project only.

- Work Monday to Saturday; Sunday is the rest day, except day 1.
- 24 and 25 December and 1 January are rest days; 26 December is a light 2-hour day.
- If a day slips, move its task to the next day and drop the lightest later task. Never skip tests or evals.
- At the end of each day, write two lines in NOTES.md: what you built and what blocked you.
- Use the AI assistant as a tutor: ask for hints first, write the code yourself, then ask for a review.

## Your requirements and where they appear

| Requirement | Days |
| --- | --- |
| Streaming with Kafka | 3-16 |
| Two microservices (Python collector, Python processor) | 6-22 |
| Backend concepts: retries, rate limits, idempotency, dead letter queue, backpressure, async, auth, caching | 10-20, 49-51 |
| Open file formats (Avro, Parquet, Delta) | 13, 23-26 |
| Airflow | 27-28, 33 |
| Spark and dbt, data quality | 29-33 |
| Big data handling | 34 (5-10 million rows); full scale in months 4 and 5 |
| AI in the project: extraction, search, assistant, evals, guardrails | 35-58 |
| FastAPI | 47-52 |
| Powerful backend: users, JWT, saved searches, alerts, outbox, tracing, security | 50-51, 77-82 |
| Streamlit UI | 59-61 |
| Monitoring: Prometheus, Grafana, alerts, tracing | 62-64 |
| CI/CD with GitHub Actions and an eval gate | 21, 65-66 |
| Kubernetes, Helm, load balancing | 67-70 |
| Free tools only | All days |

Not in the 3 months: Azure deployment, optional AI topics (MCP, fine-tuning, forecasting) and full-scale big data tests. They go in months 4 and 5.

## Month 1: setup, collector, processor (days 1 to 22)

By day 22, ads flow from the JobTech API through the Python collector and processor and Kafka, with tests and CI.

| Day | Date | Task | Done when |
| --- | --- | --- | --- |
| 1 | Sun 13 Dec | Open the project in VS Code, set up Claude Code, run `git init`, create a public GitHub repo, make the first commit. Write the Day 1 Python exercise: read `ads.json`, print one field | Repo is on GitHub with a first commit |
| 2 | Mon 14 Dec | Install Docker, run hello-world. Create a Python virtual environment. Python exercise: loop over the ads | `docker run hello-world` works |
| 3 | Tue 15 Dec | Docker Compose with one Kafka-compatible broker (Redpanda or Kafka) and Kafka UI. Create the topic `raw-ads` | Topic is visible in Kafka UI |
| 4 | Wed 16 Dec | Write a Python producer that sends the fake ads to Kafka, and a consumer that prints them | 5 messages flow through |
| 5 | Thu 17 Dec | Python exercises: remove duplicates, save to CSV. Read the JobTech docs, call the search endpoint once, save a sample response | Sample response saved in `data/` (not committed) |
| 6 | Fri 18 Dec | Create the collector project in `services/collector`: `pyproject.toml`, `src/collector/`, `tests/`. Add `httpx`, `pydantic`, `pydantic-settings` and `tenacity`. Run it with `python -m collector` | It prints hello and `pytest` finds one test |
| 7 | Sat 19 Dec | Write `docs/architecture.md` with the diagram and ad fields. Draft the Avro schema for an ad | Schema file is committed |
| 8 | Mon 21 Dec | Collector fetches one page of ads from JobTech with `httpx` and prints the JSON. Parse each ad into a Pydantic model with type hints, and fix the validation errors yourself | Ads print in the terminal as typed objects |
| 9 | Tue 22 Dec | Collector adds pagination, config from environment variables (pydantic-settings), and saves ads to a JSONL file. Use `httpx.AsyncClient` and `asyncio` | 1,000 ads saved to a file |
| 10 | Wed 23 Dec | Collector adds timeouts, retries with backoff (tenacity) and a rate limiter, with custom exception classes. Make the retry policy a small class you can swap in tests. Write unit tests with pytest | Tests pass |
| 11 | Sat 26 Dec (light, 2 hours) | Write a multi-stage collector Dockerfile (slim Python image, non-root user) and a README section | Image builds |
| 12 | Mon 28 Dec | Collector publishes ads to the `raw-ads` topic as JSON, using `confluent-kafka` with delivery callbacks and `flush()` on exit | Ads show in Kafka UI |
| 13 | Tue 29 Dec | Add the Schema Registry and switch the messages to Avro | Avro messages decode correctly |
| 14 | Wed 30 Dec | Collector skips ads it has already seen and fetches only new or changed ones. Keep the content hashes in a local SQLite file and fetch pages concurrently with an `asyncio.Semaphore` to bound the number of tasks | A second run sends only changes |
| 15 | Thu 31 Dec | Run the collector on a schedule in Compose, with JSON logs (structlog), a health and metrics endpoint (FastAPI and prometheus-client) and graceful shutdown on SIGTERM | It runs unattended |
| 16 | Sat 2 Jan | 24-hour test run. Watch the collector's memory use (docker stats) and check it stays flat. Fix crashes and write ads per hour and memory use in `NOTES.md` | 24 hours without a crash |
| 17 | Mon 4 Jan | Python processor skeleton in `services/processor-python`: async Kafka consumer, config, logging | It reads `raw-ads` and prints |
| 18 | Tue 5 Jan | Validate ads with Pydantic and normalise dates, regions and titles. Send invalid ads to a dead letter topic | Bad ads land in the dead letter topic |
| 19 | Wed 6 Jan | Change detection and idempotency using ad ID plus a content hash. Publish to `clean-ads` | Reprocessing the same ad gives no duplicate |
| 20 | Thu 7 Jan | Bounded queue for backpressure, graceful shutdown, health endpoint and retries | Stopping the service loses no messages |
| 21 | Fri 8 Jan | Unit and integration tests with pytest. Add a GitHub Actions workflow for ruff, mypy and pytest on both services | CI is green |
| 22 | Sat 9 Jan | Write docs/services.md: for each service, what it owns, reads and writes, and what happens when the other side is down. Dockerfile for the processor. Compose runs the collector, processor and Kafka together. Update README and `NOTES.md`; review month 1 | The whole flow runs with one command |

## Month 2: storage, big data, AI extraction, search (days 23 to 46)

By day 46, ads are stored in open formats, transformed with Spark and dbt, enriched by AI and searchable.

| Day | Date | Task | Done when |
| --- | --- | --- | --- |
| 23 | Mon 11 Jan | Write clean ads to Parquet files, partitioned by date | Files appear for each day |
| 24 | Tue 12 Jan | Write clean ads to Delta Lake tables. Test a schema change | A new field is added without breaking old data |
| 25 | Wed 13 Jan | Archive raw ads too. Write a replay script that rebuilds any day | One day is rebuilt correctly |
| 26 | Thu 14 Jan | Organise data into bronze, silver and gold layers. Write a script that merges small files | Layers are documented and compaction works |
| 27 | Fri 15 Jan | Run Airflow in Compose. Write the first DAG: daily compaction | The DAG runs in the UI |
| 28 | Sat 16 Jan | Add a backfill DAG and a failure alert. Test that the DAGs import | Failures show an alert |
| 29 | Mon 18 Jan | Run Spark locally in Docker. Read the Delta tables and count ads by region and occupation | Counts match a quick check |
| 30 | Tue 19 Jan | Spark job builds gold tables for skills, employers and regions | Gold Delta tables exist |
| 31 | Wed 20 Jan | Set up dbt Core. Write staging and mart models, for example skills by week | `dbt run` passes |
| 32 | Thu 21 Jan | Add dbt tests and data quality checks: not null, unique, freshness | Checks run and catch a planted error |
| 33 | Fri 22 Jan | An Airflow DAG runs Spark, dbt and the quality checks every day | The DAG is green end to end |
| 34 | Sat 23 Jan | Write a Python generator for synthetic ads (Faker and numpy), up to 5 to 10 million rows, and compare plain Python with a vectorised version. Run Spark and dbt on them and tune partitioning | Runtimes are recorded in `NOTES.md` |
| 35 | Mon 25 Jan | Label 100 ads by hand: skills, seniority, language level. Define the extraction JSON schema | 100 labelled ads in `evals/` |
| 36 | Tue 26 Jan | Label 100 more. Write the eval script with precision and recall per field. Add a simple keyword baseline | Baseline score is recorded |
| 37 | Wed 27 Jan | Build the extraction service: prompt, schema-validated JSON, retries. Use a local model through Ollama, with the provider set in config | It works on 20 ads |
| 38 | Thu 28 Jan | Run it on the 200 labelled ads and improve the prompt. Keep prompts in versioned files | Scores are recorded and beat the baseline |
| 39 | Fri 29 Jan | Compare with a free-tier hosted model on accuracy, speed and cost. Cache results by ad ID. Read `clean-ads` and write `enriched-ads` | Comparison table is in `NOTES.md` |
| 40 | Sat 30 Jan | Load enriched data into the silver and gold tables, add an Airflow task, write tests | Skills appear in the gold tables |
| 41 | Mon 1 Feb | Create embeddings locally for each ad. Store them in Postgres with pgvector | Vectors are stored |
| 42 | Tue 2 Feb | Decide how to chunk ads. Write vector search returning the top results | Similar ads come back for a test ad |
| 43 | Wed 3 Feb | Add keyword search with Postgres full-text and combine both with reciprocal rank fusion | Hybrid search returns results |
| 44 | Thu 4 Feb | Write 50 test queries with expected ads. Build an eval for recall and ranking quality | Baseline search score is recorded |
| 45 | Fri 5 Feb | Add an open reranker model and compare scores | The better setup is documented |
| 46 | Sat 6 Feb | Add a vector index in Postgres, an Airflow task to refresh embeddings, and review month 2 | Search works across all ads |

## Month 3: API, assistant, UI, monitoring, Kubernetes (days 47 to 76)

By day 76, the platform has an API, an assistant with evals, a dashboard, monitoring, CI/CD and a Kubernetes deployment.

| Day | Date | Task | Done when |
| --- | --- | --- | --- |
| 47 | Mon 8 Feb | FastAPI skeleton with `/health` and a `/v1/trends` endpoint reading the gold tables | The endpoint returns trend data |
| 48 | Tue 9 Feb | Add `/v1/search` with hybrid search, pagination and a consistent error format | Search works through the API |
| 49 | Wed 10 Feb | Make endpoints async with a database connection pool and timeouts. Write tests | Tests pass |
| 50 | Thu 11 Feb | Add users in Postgres with an Alembic migration, password hashing, JWT login with user and admin roles, and rate limiting with Redis | Too many requests return 429, and a normal user cannot call admin routes |
| 51 | Fri 12 Feb | Cache hot endpoints in Redis, version routes under `/v1`, check the OpenAPI docs. Add saved searches per user (create, list, delete). If this slips, move saved searches to day 77 | Repeated calls are faster and saved searches work per user |
| 52 | Sat 13 Feb | Dockerfile and Compose for the API. Add a k6 load test and record a baseline | Requests per second and latency are recorded |
| 53 | Mon 15 Feb | CV-to-jobs matching endpoint: rank ads for a CV text and explain matches only from the ad and CV text. The API calls the enrichment service over HTTP with a timeout and a retry. Strip personal data (email, phone) from the CV text before any model call, and fall back to a second model if the first one fails | Ranked matches come back with reasons |
| 54 | Tue 16 Feb | Define the assistant's read-only tools: trends, search, CV match. Expose them through a small MCP server | Each tool works on its own |
| 55 | Wed 17 Feb | Write the agent loop yourself: model call, tool call, result, answer, with a step limit | It answers 5 test questions |
| 56 | Thu 18 Feb | Add retrieval with citations, an "I don't know" answer, and simple memory such as the chosen region | Answers cite ads |
| 57 | Fri 19 Feb | Guardrails: validate tool arguments, keep tools read-only, test 10 ads with planted instructions (prompt injection) | Injection tests pass |
| 58 | Sat 20 Feb | Write 40 assistant test questions and 10 failure-case tests (loops, wrong tool, empty results); record how the agent handles them. Add an LLM judge and check it against your own labels | Eval scores are recorded |
| 59 | Mon 22 Feb | Streamlit app skeleton and the trends page with charts | Charts load from the API |
| 60 | Tue 23 Feb | Add the search page and the CV match page | Both pages work |
| 61 | Wed 24 Feb | Add the assistant chat page with citations and error states. Stream the answer as it is written and add a thumbs up or down button that logs bad answers | A question gets a streamed, cited answer and feedback is logged |
| 62 | Thu 25 Feb | Add Prometheus metrics to the services and a Kafka lag exporter. Run Prometheus and Grafana in Compose | Metrics appear in Grafana |
| 63 | Fri 26 Feb | Build one Grafana dashboard: services, Kafka, pipeline, AI. Add 3 alerts with Alertmanager | An alert fires in a test |
| 64 | Sat 27 Feb | Add AI call tracing and cost logging. Run the full demo and fix issues | The end-to-end demo works |
| 65 | Mon 1 Mar | GitHub Actions: build and test all services, lint, build images | All jobs are green |
| 66 | Tue 2 Mar | Add the eval gate: CI fails if extraction, search or assistant scores fall below thresholds | A lowered score fails the build |
| 67 | Wed 3 Mar | Create a kind cluster. Write Deployments, Services, ConfigMaps and Secrets for the API, processor and collector | Pods are running |
| 68 | Thu 4 Mar | Write Helm charts with values files. Install and roll back a release | Install and rollback both work |
| 69 | Fri 5 Mar | Run several API replicas behind a Service and Ingress. Add an autoscaler. Load test and kill a pod | No downtime when a pod is killed |
| 70 | Sat 6 Mar | Add Kubernetes CronJobs for batch tasks and a deploy step in GitHub Actions | The deploy runs from CI |
| 71 | Mon 8 Mar | Failure tests: stop Kafka, take the API down, send bad data. Fix gaps | Behaviour for each failure is documented |
| 72 | Tue 9 Mar | Write `docs/decisions.md` on retries, idempotency, dead letter queue, backpressure and rate limiting | Each choice has a one-line reason |
| 73 | Wed 10 Mar | Draw the architecture diagram and finish the README so it runs in 10 minutes. Add screenshots | A fresh clone runs from the README |
| 74 | Thu 11 Mar | Record a 3-minute demo video. Check that no secrets are in the repository | Video and clean repo are ready |
| 75 | Fri 12 Mar | Collect your numbers: ads per hour, extraction accuracy, search score, requests per second, runtimes. Write the CV and LinkedIn project text | Text is written with real numbers |
| 76 | Sat 13 Mar | Buffer day and final review. Publish the repository. Plan months 4 and 5 | The project is public |

## Optional week 14: Job Alerts backend (days 77 to 82)

Do this only after day 76 is done. It turns the API into a realistic backend: users save a search and get notified when a new matching ad arrives. Sunday 14 Mar is a rest day.

| Day | Date | Task | Done when |
| --- | --- | --- | --- |
| 77 | Mon 15 Mar | Alert worker: read `enriched-ads` from Kafka, match each ad against saved searches, write notification rows in Postgres | A new matching ad creates one notification |
| 78 | Tue 16 Mar | Outbox pattern: save the notification and its event in one transaction, and a relay publishes it. Make it safe to run twice | Killing the worker mid-run loses and duplicates nothing |
| 79 | Wed 17 Mar | Send email (MailHog in Compose) and webhooks, with retries, a delivery log and a dead letter table | A failed send is retried and then logged |
| 80 | Thu 18 Mar | OpenTelemetry tracing and request IDs in logs across the API and the worker | One request can be followed end to end |
| 81 | Fri 19 Mar | Security pass: `pip-audit`, `bandit`, input checks, secrets scan. Add a delete-my-data endpoint | Scans are clean and a deleted user's data is gone |
| 82 | Sat 20 Mar | Contract tests against the OpenAPI spec (schemathesis). Update `docs/decisions.md` and the README. Re-collect your numbers for the CV | Contract tests pass and the docs are updated |
