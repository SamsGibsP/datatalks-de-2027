import duckdb

con = duckdb.connect("taxi.duckdb", read_only=True)
con.sql("SELECT count(*) AS jumlah_baris FROM raw_api").show()
con.sql("SELECT * FROM raw_api LIMIT 5").show()