import duckdb

con = duckdb.connect("taxi.duckdb", read_only=True)

# 1. Ringkasan Januari 2026
con.sql("""
    SELECT count(*) AS jumlah_trip,
           count(*) FILTER (WHERE total_amount < 0) AS trip_negatif,
           round(sum(total_amount)) AS total_pendapatan
    FROM raw_trips
    WHERE tpep_pickup_datetime >= DATE '2026-01-01'
      AND tpep_pickup_datetime < DATE '2026-02-01'
""").show()

# 2. Jam paling ramai
con.sql("""
    SELECT hour(tpep_pickup_datetime) AS jam,
           count(*) AS jumlah_trip
    FROM raw_trips
    WHERE tpep_pickup_datetime >= DATE '2026-01-01'
      AND tpep_pickup_datetime < DATE '2026-02-01'
    GROUP BY jam
    ORDER BY jumlah_trip DESC
""").show()

# 3. Hari paling ramai
con.sql("""
    SELECT dayname(tpep_pickup_datetime) AS hari,
              count(*) AS jumlah_trip,
              round(count(*) / count(DISTINCT tpep_pickup_datetime::DATE)) AS rata_per_hari
    FROM raw_trips
    WHERE tpep_pickup_datetime >= DATE '2026-01-01'
      AND tpep_pickup_datetime < DATE '2026-02-01'
    GROUP BY hari
    ORDER BY jumlah_trip DESC
""").show()

# 4. Lima tanggal paling sepi
# 5. Tiga zona teratas per wilayah
con.sql("""
    WITH per_zona AS (
        SELECT z.Borough AS wilayah,
               z.Zone AS zona,
               count(*) AS jumlah_trip
        FROM raw_trips t
        JOIN raw_zones z ON t.PULocationID = z.LocationID
        WHERE t.tpep_pickup_datetime >= DATE '2026-01-01'
          AND t.tpep_pickup_datetime < DATE '2026-02-01'
        GROUP BY wilayah, zona
    ),
    peringkat AS (
        SELECT *,
               rank() OVER (PARTITION BY wilayah ORDER BY jumlah_trip DESC) AS posisi
        FROM per_zona
    )
    SELECT * FROM peringkat
    WHERE posisi <= 3
    ORDER BY wilayah, posisi
""").show(max_rows=50)