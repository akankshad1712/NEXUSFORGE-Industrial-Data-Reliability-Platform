# Threat model
Assets: tenant data, ingestion credentials, event integrity, warehouse credentials, object-store blobs and operational control plane.
Threats: cross-tenant access, replay abuse, poisoned payloads, oversized batches, secret leakage, dependency compromise, Kafka credential theft and log PII leakage.
Controls: claim-derived tenant context, RLS, bounded payload sizes, strict schemas, rate limiting at gateway, least-privilege service identities, private storage, TLS, secret manager, dependency scanning, audit trail and redacted structured logs.
Residual risks: cloud IAM and network policies depend on deployment configuration. Run security tests and threat-model review before production.
