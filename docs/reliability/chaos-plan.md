# Failure-injection plan
1. Kill API after DB commit: verify outbox dispatcher eventually publishes.
2. Kill dispatcher after Kafka publish but before mark: verify consumer inbox prevents duplicate effects.
3. Stop Kafka: verify outbox backlog grows, API behavior remains bounded, recovery drains backlog.
4. Stop PostgreSQL: readiness fails and writes fail closed.
5. Send malformed/oversized event: quarantine or reject without worker crash.
6. Revoke object-store access: retry boundedly, then alert/quarantine.
Record expected behavior, observed behavior, recovery time and evidence for every run.
