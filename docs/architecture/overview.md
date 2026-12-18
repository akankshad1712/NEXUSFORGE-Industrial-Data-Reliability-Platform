# Architecture overview
NEXUSFORGE uses ports-and-adapters boundaries. API handlers validate transport input; application services coordinate use cases; domain code owns invariants; infrastructure adapters own databases, Kafka and object storage.

## Consistency model
The ingestion transaction must write the ingestion record and outbox row atomically. The dispatcher publishes outbox records at least once. A consumer inbox table plus business writes in one transaction makes duplicate delivery harmless. This is not end-to-end exactly-once transport; it is effectively-once business effect under the stated transaction boundary.

## Partitioning
Use tenant or asset identity as a stable Kafka key when ordering per asset matters. Avoid a single hot tenant key. Partition count and key strategy must be selected from observed throughput and ordering requirements.
