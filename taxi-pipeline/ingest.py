"""Latihan Modul 1: file NYC Taxi + API -> DuckDB -> pemeriksaan data.

Jalankan: uv run ingest.py 2026-01
"""
import json
import sys
from pathlib import Path

import duckdb
import requests

bulan = sys.argv[1] if len(sys.argv) > 1 else "2026-01"
TRIPS = f"data/yellow_tripdata_{bulan}.parquet"
ZONES = "data/taxi_zone_lookup.csv"
API = "https://data.cityofnewyork.us/resource/c5iv-bn4s.json"
PER_HALAMAN = 1000
MAKS_HALAMAN = 5  # batasi dulu selama latihan


def muat_file(con):
    con.execute("CREATE OR REPLACE TABLE raw_trips AS SELECT * FROM read_parquet(?)", [TRIPS])
    con.execute("CREATE OR REPLACE TABLE raw_zones AS SELECT * FROM read_csv(?)", [ZONES])


def muat_api(con):
    """Ambil JSON per halaman, lalu simpan mentah ke DuckDB."""
    baris = []
    for halaman in range(MAKS_HALAMAN):
        r = requests.get(
            API,
            params={"$limit": PER_HALAMAN, "$offset": halaman * PER_HALAMAN, "$order": ":id"},
            timeout=30,
        )
        r.raise_for_status()
        isi = r.json()
        baris += isi
        if len(isi) < PER_HALAMAN:
            break
    Path("data/api.json").write_text(json.dumps(baris))
    con.execute("CREATE OR REPLACE TABLE raw_api AS SELECT * FROM read_json('data/api.json')")


def periksa(con):
    """Setiap query menghitung baris bermasalah; hasil yang baik adalah 0."""
    awal = f"DATE '{bulan}-01'"
    cek = {
        "tabel kosong": "SELECT (count(*) = 0)::INT FROM raw_trips",
        "waktu jemput kosong": "SELECT count(*) FROM raw_trips WHERE tpep_pickup_datetime IS NULL",
        "di luar bulan": f"""SELECT count(*) FROM raw_trips
            WHERE tpep_pickup_datetime < {awal}
               OR tpep_pickup_datetime >= {awal} + INTERVAL 1 MONTH""",
        "baris duplikat": """SELECT (SELECT count(*) FROM raw_trips)
            - (SELECT count(*) FROM (SELECT DISTINCT * FROM raw_trips))""",
        "zona Unknown atau luar NYC": """SELECT count(*) FROM raw_trips t
            JOIN raw_zones z ON t.PULocationID = z.LocationID
            WHERE z.Borough IN ('Unknown', 'N/A')""",
        "zona tidak dikenal": """SELECT count(*) FROM raw_trips t
            ANTI JOIN raw_zones z ON t.PULocationID = z.LocationID""",
        "nilai negatif": "SELECT count(*) FROM raw_trips WHERE total_amount < 0",
        "jarak nol": "SELECT count(*) FROM raw_trips WHERE trip_distance <= 0",
        "durasi nol": "SELECT count(*) FROM raw_trips WHERE tpep_dropoff_datetime <= tpep_pickup_datetime",
    }
    for nama, sql in cek.items():
        jumlah = con.execute(sql).fetchall()[0][0]
        print("OK   " if jumlah == 0 else "CEK  ", nama, jumlah)


with duckdb.connect("taxi.duckdb") as con:
    muat_file(con)
    muat_api(con)
    periksa(con)
