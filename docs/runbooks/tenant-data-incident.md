# Runbook: suspected cross-tenant data exposure
1. Disable affected endpoint/consumer if exposure is ongoing.
2. Preserve audit logs and deployment identifiers.
3. Identify tenant scope and affected records.
4. Rotate compromised credentials and revoke sessions.
5. Verify RLS, claims mapping, worker tenant context and pooled connection reset.
6. Notify incident owner and follow organizational response policy.
7. Add regression tests before restoring traffic.
