# Pipeline taksi NYC

Memuat data taksi kuning New York Januari 2026 ke DuckDB,
memeriksa mutunya, lalu menganalisisnya dengan SQL.

## Cara menjalankan
1. Pasang uv, lalu jalankan `uv sync`.
2. Buat folder `data/`.
3. Unduh data Yellow Taxi Januari 2026 dan Taxi Zone Lookup
   dari situs TLC, simpan di folder `data/`.
4. Jalankan `uv run ingest.py 2026-01`.
5. Jalankan `uv run analisis.py` untuk melihat hasil analisis.

## Skrip lain
- `cuaca.py`: data cuaca dari Open-Meteo, digabung dengan jumlah perjalanan
- `layanan.py`: perbandingan taksi kuning dengan layanan seperti Uber dan Lyft
- `selisih.py`: pemeriksaan selisih dengan rekap resmi

## Temuan
- Jam paling ramai adalah pukul 18.00-18.59 dengan 265.574 perjalanan,
  sekitar 9 kali lipat pukul 04.00-04.59 yang paling sepi (28.673).
- Pada 25 Januari, saat badai salju, hanya ada 44.858 perjalanan,
  sekitar 41% dari rata-rata tiga hari Minggu lainnya. Salju yang lebih
  ringan pada 18 Januari tidak menunjukkan penurunan serupa.
- Dibanding layanan seperti Uber dan Lyft (20,9 juta penjemputan),
  taksi kuning jauh lebih kecil (3,6 juta). Temuan di sini hanya berlaku
  untuk taksi kuning.
- Yang belum terjawab: file mentah berisi 116.939 perjalanan (sekitar 3%)
  lebih banyak daripada rekap resmi NYC Open Data. Membuang semua baris
  bermasalah tidak menjelaskan selisih ini.