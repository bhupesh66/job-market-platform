# Backend concepts: what the project builds and what I learn as a concept

There are 97 topics on the 10 backend cards. The project builds 53 of them. The other 44 are taught as a "concept of the day" on project days 7 to 48 (one a day, 5 minutes), and every concept uses an example from this project. This file does not change docs/daily-plan.md.

## Built in the project (53)

| Card | Built topics | Days |
|---|---|---|
| 1. Backend | HTTP methods and status codes | 47, 48 |
| 2. Scalability | Horizontal vs vertical, load balancing, stateless services, autoscaling, single point of failure | 67, 69, 71 |
| 3. API design | REST principles, idempotency, pagination, versioning, rate limiting, error handling, authentication, backward compatibility, webhooks | 9, 10, 14, 19, 47-51, 79 |
| 4. Database | Indexing, transactions, (de)normalization, joins, connection pooling | 31, 43, 46, 49, 78 |
| 5. Caching | Cache-aside, TTL, Redis, invalidation | 39, 51 |
| 6. Auth and security | AuthN vs AuthZ, JWT, password hashing, RBAC, SQL injection | 50, 81 |
| 7. Distributed systems | Idempotent retries | 10, 14, 19, 78 |
| 8. Microservices | Monolith vs microservices, API gateway (Ingress), service discovery, circuit breaker, sync vs async calls, Docker, Kubernetes basics, distributed tracing | 11, 22, 49, 53, 67-70, 80 |
| 9. Messaging | Kafka, pub/sub vs queues, at-least-once vs exactly-once, ordering, dead letter queue, consumer groups, backpressure | 3-20 |
| 10. Performance | p95/p99 latency, throughput, logs/metrics/traces, retries with backoff, timeouts, throttling, failover, health checks | 10, 15, 20, 52, 62-64, 69 |

## Concept of the day (44 topics, days 7 to 48)

How it works: at the start of a project day, Claude explains that day's concept in 3 short sentences, shows how it appears in this project, and gives a Python example. After that, I say it back in 2 sentences. Claude marks it done here. If a day slips, the concept moves to the next day.

| Day | Concept | Card | Done |
|---|---|---|---|
| 7 | What happens when you type a URL | 1 | [ ] |
| 8 | DNS | 1 | [ ] |
| 9 | HTTP vs HTTPS | 1 | [ ] |
| 10 | HTTPS/TLS | 6 | [ ] |
| 11 | TCP vs UDP | 1 | [ ] |
| 12 | REST vs gRPC | 1 | [ ] |
| 13 | Processes vs threads | 1 | [ ] |
| 14 | Race conditions | 1 | [ ] |
| 15 | Deadlocks | 1 | [ ] |
| 16 | CAP theorem | 7 | [ ] |
| 17 | Consistency models and eventual consistency | 7 | [ ] |
| 18 | RabbitMQ vs Kafka | 9 | [ ] |
| 19 | Event sourcing | 9 | [ ] |
| 20 | CQRS | 9 | [ ] |
| 21 | 2PC vs Saga | 7 | [ ] |
| 22 | Database per service | 8 | [ ] |
| 23 | Sharding | 2 | [ ] |
| 24 | Consistent hashing | 7 | [ ] |
| 25 | Replication and quorum | 7 | [ ] |
| 26 | Leader election | 7 | [ ] |
| 27 | Raft | 7 | [ ] |
| 28 | Distributed locks | 7 | [ ] |
| 29 | SQL vs NoSQL | 4 | [ ] |
| 30 | ACID | 4 | [ ] |
| 31 | Isolation levels | 4 | [ ] |
| 32 | Database replication | 4 | [ ] |
| 33 | Read replicas | 2 | [ ] |
| 34 | N+1 and query optimization | 4 | [ ] |
| 35 | Write-through vs write-back | 5 | [ ] |
| 36 | LRU and LFU | 5 | [ ] |
| 37 | Cache stampede | 5 | [ ] |
| 38 | Distributed caching | 5 | [ ] |
| 39 | Redis vs Memcached | 5 | [ ] |
| 40 | CDN, and browser caching | 2, 5 | [ ] |
| 41 | REST vs GraphQL | 3 | [ ] |
| 42 | Sessions and cookies | 6 | [ ] |
| 43 | OAuth 2.0 | 6 | [ ] |
| 44 | SSO and OpenID Connect | 6 | [ ] |
| 45 | XSS and CSRF | 6 | [ ] |
| 46 | Service mesh | 8 | [ ] |
| 47 | SLA, SLO and SLI | 10 | [ ] |
| 48 | Disaster recovery | 10 | [ ] |

## Optional small builds that make a concept real (use existing days)

| Concept | Small build | Day |
|---|---|---|
| SLO and SLI | Put one SLO (for example 99% of requests under 500 ms) on the Grafana dashboard | 63 |
| Cache stampede | Add a lock so one request refills a hot cache key | 51 |
| N+1 queries | Write one API test that counts database queries per request | 49 |
| TLS | Add a self-signed TLS certificate to the Kubernetes Ingress | 69 |
| Race condition | Write one test that shows a race, then fix it with a lock | 14 |
| Disaster recovery | Write a short restore note: rebuild a day from raw ads (replay) | 25 |
