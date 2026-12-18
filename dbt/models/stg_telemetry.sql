{{ config(materialized='view') }}
select
  cast(event_id as varchar) as event_id,
  cast(tenant_id as varchar) as tenant_id,
  cast(asset_id as varchar) as asset_id,
  cast(metric as varchar) as metric,
  cast(value as double) as metric_value,
  cast(observed_at as timestamp) as observed_at
from {{ source('raw', 'telemetry_events') }}
where event_id is not null
