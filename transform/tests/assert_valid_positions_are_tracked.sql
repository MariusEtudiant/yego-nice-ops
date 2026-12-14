select city, snapshot_ts, count(*) as n_untracked
from {{ ref('stg_vehicle_snapshots') }}
where is_valid_position and track_id is null
group by all
