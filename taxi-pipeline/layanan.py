import json
from pathlib import Path

import duckdb
import requests

API = "https://data.cityofnewyork.us/resource/c5iv-bn4s.json"
PER_HALAMAN = 1000

baris = []
offset = 0
while True:
    r = requests.get(
        API,
        params={
            "$where": "metric_month = '2026-01-01' AND pickup_dropoff = 'Pick-up'",
            "$order": ":id",
            "$limit": PER_HALAMAN,
            "$offset": offset,
        },
        timeout=30,
    )
    r.raise_for_status()
    halaman = r.json()
    baris += halaman
    print("offset", offset, "->", len(halaman), "baris")
    if len(halaman) < PER_HALAMAN:
        break
    offset += PER_HALAMAN

if not baris:
    raise SystemExit("API tidak mengembalikan data. Cek filter $where.")

Path("data/layanan.json").write_text(json.dumps(baris))

with duckdb.connect("taxi.duckdb") as con:
    con.execute("CREATE OR REPLACE TABLE raw_layanan AS SELECT * FROM read_json('data/layanan.json')")
    con.sql("""
        SELECT industry AS layanan,
               count(*) AS jumlah_zona,
               sum(trip_count::BIGINT) AS jumlah_trip
        FROM raw_layanan
        GROUP BY layanan
        ORDER BY jumlah_trip DESC
    """).show()