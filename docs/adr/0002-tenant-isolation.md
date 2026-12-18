# ADR 0002: Tenant isolation
Status: Accepted.
Decision: Tenant identity is derived from verified authentication claims, never trusted from payload fields. PostgreSQL RLS is defense in depth.
Consequences: Every DB transaction must set tenant context; background workers must establish tenant context from the event envelope. Test pooled-connection context reset.
