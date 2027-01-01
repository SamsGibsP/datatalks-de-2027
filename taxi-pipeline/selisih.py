import duckdb

con = duckdb.connect("taxi.duckdb", read_only=True)
con.sql("""
    SELECT count(*) - 3607950 AS selisih,
           count(*) FILTER (WHERE total_amount < 0) AS nilai_negatif,
           count(*) FILTER (WHERE trip_distance <= 0) AS jarak_nol,
           count(*) FILTER (WHERE tpep_dropoff_datetime <= tpep_pickup_datetime) AS durasi_nol,
           count(*) FILTER (WHERE PULocationID IN (264, 265)) AS zona_tak_jelas,
           count(*) FILTER (WHERE total_amount < 0
                               OR trip_distance <= 0
                               OR tpep_dropoff_datetime <= tpep_pickup_datetime
                               OR PULocationID IN (264, 265)) AS salah_satu
    FROM raw_trips
""").show()