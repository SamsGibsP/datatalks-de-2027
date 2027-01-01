-- Gagal jika ada perjalanan yang hilang atau terhitung ganda
with hasil as (
    select sum(jumlah_trip) as total from {{ ref('trip_harian') }}
),
asal as (
    select count(*) as total from {{ ref('stg_trips') }}
)
select hasil.total as total_hasil, asal.total as total_asal
from hasil
cross join asal
where hasil.total is distinct from asal.total