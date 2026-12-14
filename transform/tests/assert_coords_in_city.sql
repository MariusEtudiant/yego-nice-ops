{{ config(severity = 'warn') }}

select *
from {{ ref('stg_vehicle_snapshots') }}
where not is_valid_position
