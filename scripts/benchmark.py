from pathlib import Path
import csv
import sys
from time import perf_counter

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.hash_table import HashTable
from src.package import Paket

PACKAGES_CSV = ROOT / "data" / "packages.csv"


def muat_paket_dari_csv(csv_path=PACKAGES_CSV):
    """Memuat seluruh paket dari dataset aplikasi."""
    packages = []

    with Path(csv_path).open(
        "r",
        encoding="utf-8-sig",
        newline=""
    ) as file:
        reader = csv.DictReader(file)
        required = {
            "nomor_resi",
            "pengirim",
            "penerima",
            "gedung_tujuan",
            "berat",
            "status",
        }

        if not required.issubset(reader.fieldnames or []):
            raise ValueError("Header packages.csv tidak sesuai format.")

        for row in reader:
            packages.append(Paket(
                row["nomor_resi"],
                row["pengirim"],
                row["penerima"],
                row["gedung_tujuan"],
                float(row["berat"]),
                row["status"],
            ))

    if not packages:
        raise ValueError("Dataset packages.csv masih kosong.")

    return packages


def waktu_rata_rata_pencarian(table, keys, pengulangan=200):
    mulai = perf_counter()

    for _ in range(pengulangan):
        for key in keys:
            table.search(key)

    selesai = perf_counter()
    jumlah_pencarian = pengulangan * len(keys)

    return (selesai - mulai) / jumlah_pencarian


def bangun_hash_table(packages, auto_resize):
    table = HashTable(
        capacity=128,
        max_load_factor=0.75,
        auto_resize=auto_resize,
    )

    for package in packages:
        table.insert(package.nomor_resi, package)

    return table


def main():
    packages = muat_paket_dari_csv()
    keys = [package.nomor_resi for package in packages]

    # Kontrol: pertahankan kapasitas awal 128 untuk mengukur kondisi sebelum resize.
    sebelum = bangun_hash_table(packages, auto_resize=False)

    # Perlakuan: aktifkan mekanisme resize otomatis saat load factor > 0.75.
    sesudah = bangun_hash_table(packages, auto_resize=True)

    hasil = []

    for label, table in [
        ("Sebelum resizing", sebelum),
        ("Sesudah resizing", sesudah),
    ]:
        hasil.append({
            "kondisi": label,
            "jumlah_data": table.size,
            "kapasitas_akhir": table.capacity,
            "load_factor": round(table.load_factor(), 4),
            "collision": table.total_collisions,
            "rata_rata_search_detik": round(
                waktu_rata_rata_pencarian(table, keys), 10
            ),
        })

    output = ROOT / "results" / "benchmark.csv"
    output.parent.mkdir(parents=True, exist_ok=True)

    with output.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=hasil[0].keys())
        writer.writeheader()
        writer.writerows(hasil)

    print(f"HASIL BENCHMARK {len(packages)} PAKET")
    print("Dataset:", PACKAGES_CSV)

    for row in hasil:
        print(row)

    print("\nFile hasil:", output)


if __name__ == "__main__":
    main()
