-- Reference policy: validate with your actual role model before production use.
ALTER TABLE ingestions ENABLE ROW LEVEL SECURITY;
ALTER TABLE ingestions FORCE ROW LEVEL SECURITY;
CREATE POLICY tenant_isolation_ingestions ON ingestions
USING (tenant_id = current_setting('app.tenant_id', true))
WITH CHECK (tenant_id = current_setting('app.tenant_id', true));

ALTER TABLE outbox ENABLE ROW LEVEL SECURITY;
ALTER TABLE outbox FORCE ROW LEVEL SECURITY;
CREATE POLICY tenant_isolation_outbox ON outbox
USING (tenant_id = current_setting('app.tenant_id', true))
WITH CHECK (tenant_id = current_setting('app.tenant_id', true));
