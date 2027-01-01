with per_jam as (
    select
        z.wilayah,
        hour(t.waktu_jemput) as jam,
        count(*) as jumlah_trip
    from {{ ref('stg_trips') }} t
    join {{ ref('stg_zones') }} z on t.zona_jemput_id = z.zona_id
    group by z.wilayah, jam
),

peringkat as (
    select
        *,
        row_number() over (partition by wilayah order by jumlah_trip desc, jam) as posisi
    from per_jam
)

select wilayah, jam, jumlah_trip
from peringkat
where posisi = 1