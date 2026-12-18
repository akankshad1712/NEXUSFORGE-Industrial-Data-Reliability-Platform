# NEXUSFORGE — Industrial Data Reliability Platform
### Designed & engineered by Akanksha Deshmukh

**Python · FastAPI · PostgreSQL · Kafka · Airflow · dbt · Snowflake · Azure · Kubernetes**

NEXUSFORGE is an enterprise-style reference platform for ingesting industrial telemetry and business events, validating data contracts, processing events asynchronously, preserving auditability, and serving governed analytics.

> **Engineering honesty:** This repository provides a substantial local-first implementation and cloud/infrastructure integration points. It is not represented as production-certified. Cloud deployment, broker/database failure drills, load tests, SLO attainment and disaster recovery must be executed in a real environment before claiming those outcomes.

## Why this project is different
- Transactional outbox pattern to bridge database commits and asynchronous event publication.
- Idempotent ingestion and consumer-side deduplication.
- Tenant-aware data access with PostgreSQL RLS policy examples.
- Versioned data contracts and compatibility checks.
- Retry scheduling, dead-letter quarantine and controlled replay.
- Backpressure-aware worker controls and bounded concurrency.
- Data quality checks, lineage metadata and reproducible batch manifests.
- Airflow orchestration, dbt transformations and warehouse adapter boundaries.
- OpenTelemetry-ready tracing, Prometheus metrics, structured logs and SLO definitions.
- Threat model, ADRs, runbooks, chaos plan and performance-test scenarios.

## Architecture
```mermaid
flowchart LR
  S[Industrial devices / APIs / files] --> G[FastAPI ingestion gateway]
  G --> P[(PostgreSQL)]
  G --> O[Transactional outbox]
  O --> D[Outbox dispatcher]
  D --> K[(Kafka)]
  K --> W[Python processing workers]
  W --> P
  W --> R[Raw object storage]
  W --> Q[DLQ / replay]
  P --> A[Airflow]
  A --> T[dbt transformations]
  T --> WH[(Snowflake / warehouse)]
  WH --> C[Cube semantic layer]
  G --> M[Metrics / traces / logs]
  W --> M
```

## Repository map
- `src/nexusforge/api`: HTTP API, auth dependencies and request schemas
- `src/nexusforge/domain`: contracts, validation and domain events
- `src/nexusforge/application`: ingestion, outbox, idempotency and replay use cases
- `src/nexusforge/infrastructure`: SQLAlchemy, Kafka, storage, telemetry and resilience adapters
- `src/nexusforge/workers`: outbox dispatcher and event consumer
- `tests`: unit and integration test foundations
- `airflow/`, `dbt/`, `cube/`: analytics workflow
- `infra/terraform/`, `deploy/helm/`: cloud and Kubernetes deployment assets
- `docs/`: ADRs, threat model, SLOs, runbooks and verification plans

## Quick start (local development)
1. Copy `.env.example` to `.env`.
2. Start dependencies: `docker compose up -d postgres redpanda minio`.
3. Install: `python -m venv .venv && . .venv/bin/activate && pip install -e ".[dev]"`.
4. Run migrations: `alembic upgrade head`.
5. Start API: `uvicorn nexusforge.main:app --reload`.
6. Run tests: `pytest -q`.

The compose stack uses Redpanda as a Kafka-compatible local broker. Production Kafka, Azure Blob and Snowflake credentials are intentionally externalized.

## Core API
- `GET /health/live` — liveness
- `GET /health/ready` — dependency readiness
- `POST /v1/ingestions` — submit an event batch (requires tenant context)
- `GET /v1/ingestions/{ingestion_id}` — status
- `GET /v1/contracts/{name}/{version}` — contract metadata
- `POST /v1/dead-letters/{event_id}/replay` — authorized replay request

## Engineering guarantees (design intent, not unverified claims)
| Concern | Design mechanism | Evidence required |
|---|---|---|
| DB-to-broker consistency | Transactional outbox | Crash/restart integration test |
| Duplicate delivery | Idempotency key + consumer inbox | Duplicate-event test |
| Tenant boundaries | Tenant claims + RLS migration | Cross-tenant negative tests |
| Poison messages | Retry policy + DLQ | Replay and quarantine tests |
| Schema changes | Contract versions + compatibility gate | Backward/forward compatibility tests |
| Performance | Bounded worker concurrency | Load test report |
| Availability | Health checks, probes, SLOs | Fault-injection exercise |

## PTC role alignment
Python, FastAPI, REST/HTTP, JSON, PostgreSQL, SQLAlchemy, migrations, data ingestion, structured/semi-structured data, batch and event-driven workflows, Kafka/message queues, retries, status tracking, Airflow DAGs, dbt, Snowflake adapter, Azure Blob adapter, Docker, Kubernetes, Helm, Terraform, CI/CD, tests, logs, metrics, alerts/runbooks, OAuth/JWT foundations and data validation.

## Before publishing
- Run the full local stack and attach test output.
- Configure and verify Azure Blob and Snowflake in a sandbox.
- Run Airflow and dbt end-to-end.
- Run load, chaos, recovery and tenant-isolation tests.
- Replace illustrative SLO targets with measured results.
- Never publish credentials, tokens or fabricated benchmark/coverage numbers.
