select
    tpep_pickup_datetime as waktu_jemput,
    tpep_dropoff_datetime as waktu_turun,
    PULocationID as zona_jemput_id,
    trip_distance as jarak_mil,
    total_amount as total_bayar
from {{ source('mentah', 'raw_trips') }}
where tpep_pickup_datetime >= date '2026-01-01'
  and tpep_pickup_datetime < date '2026-02-01'
