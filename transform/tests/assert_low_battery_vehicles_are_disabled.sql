{{ config(severity = 'warn') }}

select *
from {{ ref('stg_vehicle_snapshots') }}
where not is_disabled
  and battery_pct < {{ var("disable_battery_pct") }}
