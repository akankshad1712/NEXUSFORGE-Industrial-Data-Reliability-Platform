# Reliability objectives (proposed targets)
- API availability: 99.9% monthly, excluding planned maintenance.
- Ingestion acceptance latency: p95 < 300 ms for payloads <= 100 records.
- Event processing freshness: 99% of accepted events processed within 60 seconds.
- Data loss: zero committed ingestion rows without a corresponding outbox record.
These are target objectives, not measured results. Establish dashboards and measure in a representative environment before publishing attainment.
