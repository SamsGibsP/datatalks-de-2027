select
    LocationID as zona_id,
    case Borough
        when 'Unknown' then 'Tidak diketahui'
        when 'N/A' then 'Luar NYC'
        else Borough
    end as wilayah,
    Zone as zona
from {{ source('mentah', 'raw_zones') }}