select
    t.waktu_jemput::date as tanggal,
    z.wilayah,
    count(*) as jumlah_trip,
    round(sum(t.total_bayar), 2) as pendapatan
from {{ ref('stg_trips') }} t
join {{ ref('stg_zones') }} z on t.zona_jemput_id = z.zona_id
group by all
