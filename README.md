# Data Engineering Zoomcamp 2027

My notes, exercises and homework for the
[Data Engineering Zoomcamp](https://datatalks.club/courses/de-zoomcamp),
a free course by DataTalks.Club.

The exercises use New York City taxi data and run locally with DuckDB,
so no cloud account is needed.

## Contents

| Folder | Topic | Tools | Status |
|---|---|---|---|
| [`taxi-pipeline`](taxi-pipeline) | Load files and API data, check data quality, analyse with SQL | Python, DuckDB, uv | Practice done |
| [`taxi-dbt`](taxi-dbt) | Turn raw tables into tested models | dbt, DuckDB | In progress |

These are practice projects I built before the cohort started.
Official homework will be added from 18 January 2027.

## What I found in the January 2026 data

- **Busiest hour:** 6 pm, with 265,574 trips, about nine times the quietest hour (4 am).
- **Snowstorm effect:** only 44,858 trips on 25 January, about 41% of the average
  of the other three Sundays.
- **Open question:** the raw file has 116,939 more trips (about 3%) than the
  official NYC Open Data summary. Removing every suspicious row does not explain it.

More detail is in the [`taxi-pipeline` README](taxi-pipeline/README.md) (in Indonesian).

## How to run

You need [uv](https://docs.astral.sh/uv/) and Git.

```bash
git clone https://github.com/SamsGibsP/datatalks-de-2027.git
cd datatalks-de-2027/taxi-pipeline
uv sync
mkdir data
```

Download these two files from the
[NYC TLC website](https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page)
into `data/`:

- Yellow Taxi Trip Records, January 2026 (`yellow_tripdata_2026-01.parquet`)
- Taxi Zone Lookup Table (`taxi_zone_lookup.csv`)

Then load and analyse the data:

```bash
uv run ingest.py 2026-01
uv run analisis.py
```

Data files and databases are not stored in this repository.

## Data sources

- [NYC TLC Trip Record Data](https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page)
- [NYC Open Data](https://data.cityofnewyork.us/d/c5iv-bn4s)
- [Open-Meteo](https://open-meteo.com/) historical weather
