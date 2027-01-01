import duckdb

con = duckdb.connect("taxi.duckdb", read_only=True)

con.sql("SELECT count(*) AS jumlah_trip FROM raw_trips").show()

con.sql("""
    SELECT tpep_pickup_datetime, tpep_dropoff_datetime, trip_distance, total_amount
    FROM raw_trips
    WHERE tpep_pickup_datetime < DATE '2026-01-01'
       OR tpep_pickup_datetime >= DATE '2026-02-01'
    ORDER BY tpep_pickup_datetime
""").show()