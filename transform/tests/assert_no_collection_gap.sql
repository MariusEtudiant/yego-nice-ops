{{ config(severity = 'warn') }}

select city, snapshot_at_local, seconds_since_previous
from {{ ref('stg_snapshots') }}
where seconds_since_previous > {{ var("gap_tolerance_s") }}
