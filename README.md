# CampusLogix

Purwarupa sistem manajemen paket dan rute logistik kampus.

## Struktur Data dan Algoritma

- Hash Table mandiri dengan fungsi hash polynomial basis 31.
- Separate Chaining menggunakan Linked List.
- Insert, Search, dan Delete.
- Load Factor, Dynamic Resizing, dan Rehashing.
- Graph tak berarah berbobot menggunakan Adjacency List.
- BFS untuk mencari rute dengan jumlah transit paling sedikit.
- DFS untuk menelusuri seluruh vertex yang dapat dijangkau.
- Queue FIFO untuk antrean pengiriman.
- Riwayat aktivitas pengiriman.

## Menjalankan Aplikasi

Jalankan dari folder utama CampusLogix:

```bash
python -m src.main
```

## Dataset dan Benchmark

- `data/packages.csv` berisi 150 data paket dummy untuk pengujian aplikasi.
- Jalankan `python scripts/benchmark.py` dari folder utama proyek untuk membandingkan collision dan rata-rata waktu pencarian sebelum serta sesudah resizing menggunakan dataset CSV yang sama.
- Tabel kontrol sebelum resizing menonaktifkan resize otomatis hanya untuk keperluan pembandingan; aplikasi utama tetap menggunakan resize otomatis secara default.

## Nama Titik pada Graf Kampus (Data Simulasi)

- Titik awal: Pos Logistik Kampus.
- Kantor Rektorat, Gedung Fakultas Teknik, Gedung Fakultas Ekonomi, Gedung Fakultas Hukum, Perpustakaan.
- Laboratorium Komputer, Auditorium, Gedung Perkuliahan, Gedung Kemahasiswaan, Kantin.
- Masjid, Gedung Administrasi, Lapangan Kampus, dan Asrama Mahasiswa.

Nama lokasi menggunakan istilah umum fasilitas kampus untuk kebutuhan simulasi. Topologi graf, 20 edge, dan bobot jarak tidak diubah.

## Membuat Ulang Gambar Peta dan Traversal

Instal dependensi visualisasi terlebih dahulu:

```bash
pip install -r requirements.txt
```

Buat ulang gambar peta graf:

```bash
python scripts/visualize_graph.py
```

Buat ulang gambar dan keluaran terminal BFS/DFS:

```bash
python scripts/visualize_traversals.py
```

Hasil gambar tersimpan di folder `results/`.

## Catatan pembaruan nama lokasi

Nama lokasi telah disesuaikan menjadi nama fasilitas umum di lingkungan kampus.
Titik awal distribusi adalah **Pos Logistik Kampus**. Seluruh tujuan pada
`data/packages.csv` telah diselaraskan dengan vertex pada `data/campus_graph.json`.
Jumlah vertex (15), edge (20), bobot jalur, dan jumlah paket (150) dipertahankan.
Gambar pada folder `results/` dibuat ulang dari graph terbaru.
