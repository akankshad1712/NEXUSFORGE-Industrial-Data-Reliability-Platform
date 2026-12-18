# Feature maturity matrix

Legend: Implemented = executable code exists; Foundation = interfaces/examples exist but production wiring is incomplete; Planned = documented work only.

| Capability | Maturity | Evidence / caveat |
|---|---|---|
| FastAPI REST service | Implemented | Local health and contract routes; ingestion acceptance currently uses an in-memory use-case stub |
| Pydantic request validation | Implemented | Strict telemetry schema and bounded record count |
| Idempotency fingerprint | Implemented | Stable tenant/key/payload hash helper; database persistence path still required |
| Transactional outbox | Foundation | Domain port, SQL model and dispatcher; repository transaction/claim adapter still required |
| Kafka publisher | Foundation | Async producer with idempotence and all acknowledgements; deployment test required |
| Consumer inbox dedupe | Foundation | Consumer boundary; transactional repository adapter required |
| Retry with jitter | Implemented | Pure retry decision helper; persistent scheduler integration required |
| DLQ replay authorization | Implemented | Tenant and reason validation; durable replay publisher adapter required |
| PostgreSQL schema models | Foundation | SQLAlchemy models; production migration chain and repository layer need completion |
| PostgreSQL RLS | Foundation | SQL policy example; role/pool integration and cross-tenant tests required |
| Circuit breaker / backpressure | Implemented | In-process primitives; not distributed coordination |
| Object storage port | Foundation | S3-compatible adapter; Azure SDK adapter and integration tests required |
| Airflow | Foundation | DAG source; Airflow runtime not included in compose |
| dbt | Foundation | Model and tests; profile/source/warehouse execution must be configured |
| Snowflake | Planned integration | Dependency extra and architecture target; live connector not wired |
| Cube | Foundation | Semantic model example; deployment and auth required |
| Azure Terraform | Foundation | Resource group and private blob storage baseline; AKS, identity, network and policy modules required |
| Kubernetes / Helm | Foundation | API deployment and service; production secrets, ingress, autoscaling and policies required |
| CI | Implemented baseline | Ruff and pytest; add security, type, migration and integration gates |
| Observability | Foundation | Structured logging and health routes; tracing/exporter and alert rules required |
| Chaos / load / DR | Planned | Test plans documented; no measured reports included |

## Verification performed for this artifact
- Python source compilation: passed.
- Automated unit/API test suite: 10 passed.
- Docker, Kafka, PostgreSQL, Airflow, dbt, Azure, Snowflake and Kubernetes end-to-end execution: not run in this build environment.
