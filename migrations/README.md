# Database migrations
Use Alembic migrations for schema changes. The SQL in `rls_tenant_policies.sql` is a PostgreSQL RLS reference migration.
Before enabling RLS in production, ensure every transaction sets `app.tenant_id` and connection pooling resets session state.
