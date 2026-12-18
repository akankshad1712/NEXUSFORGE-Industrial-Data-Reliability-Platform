cube(`Telemetry`, {
  sql: `SELECT * FROM analytics.stg_telemetry`,
  measures: {
    eventCount: { type: `count` },
    averageValue: { sql: `metric_value`, type: `avg` }
  },
  dimensions: {
    tenantId: { sql: `tenant_id`, type: `string` },
    assetId: { sql: `asset_id`, type: `string` },
    metric: { sql: `metric`, type: `string` },
    observedAt: { sql: `observed_at`, type: `time` }
  }
});
