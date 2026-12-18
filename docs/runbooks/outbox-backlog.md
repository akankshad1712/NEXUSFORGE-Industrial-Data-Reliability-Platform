# Runbook: outbox backlog
1. Check oldest pending age, pending count and dispatcher error rate.
2. Verify Kafka reachability, topic health, credentials and partition availability.
3. Inspect representative failures without exposing payload secrets/PII.
4. Restore broker connectivity or credentials.
5. Resume dispatcher gradually; monitor broker throttling and DB load.
6. Confirm oldest pending age returns to SLO and reconcile accepted vs published counts.
