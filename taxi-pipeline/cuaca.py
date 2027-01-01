import duckdb
import requests

API = "https://archive-api.open-meteo.com/v1/archive"

r = requests.get(
    API,
    params={
        "latitude": 40.78,
        "longitude": -73.97,
        "start_date": "2026-01-01",
        "end_date": "2026-01-31",
        "daily": "temperature_2m_mean,snowfall_sum",
        "timezone": "America/New_York",
    },
    timeout=30,
)
r.raise_for_status()
harian = r.json()["daily"]

baris = list(zip(harian["time"], harian["temperature_2m_mean"], harian["snowfall_sum"]))

with duckdb.connect("taxi.duckdb") as con:
    con.execute("CREATE OR REPLACE TABLE raw_cuaca (tanggal DATE, suhu_c DOUBLE, salju_cm DOUBLE)")
    con.executemany("INSERT INTO raw_cuaca VALUES (?, ?, ?)", baris)

    con.sql("""
        WITH trip_harian AS (
            SELECT tpep_pickup_datetime::DATE AS tanggal,
                   count(*) AS jumlah_trip
            FROM raw_trips
            GROUP BY tanggal
        )
        SELECT c.tanggal, dayname(c.tanggal) AS hari, c.suhu_c, c.salju_cm, t.jumlah_trip
        FROM raw_cuaca c
        JOIN trip_harian t ON c.tanggal = t.tanggal
        ORDER BY c.salju_cm DESC
        LIMIT 5
    """).show()