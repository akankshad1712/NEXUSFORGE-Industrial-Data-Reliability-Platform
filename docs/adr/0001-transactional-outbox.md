# ADR 0001: Transactional outbox
Status: Accepted.
Context: Direct DB write followed by Kafka publish can lose or duplicate events when either side fails.
Decision: Persist the business row and outbox row in one database transaction; publish asynchronously; consumers deduplicate with an inbox.
Consequences: At-least-once delivery, operational outbox monitoring, retention/cleanup and replay procedures are required.
