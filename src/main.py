import csv
from pathlib import Path

from .bfs import bfs
from .dfs import dfs
from .graph import START_VERTEX, load_graph_from_json
from .hash_table import HashTable
from .history import DeliveryHistory
from .package import Paket
from .queue import DeliveryQueue


BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"

PACKAGES_CSV = DATA_DIR / "packages.csv"
GRAPH_JSON = DATA_DIR / "campus_graph.json"


def load_packages(table: HashTable, csv_path: Path = PACKAGES_CSV) -> int:
    """Memuat seluruh data paket dari CSV ke Hash Table."""

    count = 0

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
            "status"
        }

        if not required.issubset(reader.fieldnames or []):
            raise ValueError(
                "Header packages.csv tidak sesuai format."
            )

        for row in reader:
            package = Paket(
                row["nomor_resi"],
                row["pengirim"],
                row["penerima"],
                row["gedung_tujuan"],
                float(row["berat"]),
                row["status"],
            )

            table.insert(package.nomor_resi, package)
            count += 1

    return count


def append_package_to_csv(package: Paket, csv_path: Path = PACKAGES_CSV) -> None:
    """Menyimpan paket baru ke CSV."""

    path = Path(csv_path)

    with path.open(
        "a",
        encoding="utf-8",
        newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            package.nomor_resi,
            package.pengirim,
            package.penerima,
            package.gedung_tujuan,
            package.berat,
            package.status,
        ])


def update_package_status_in_csv(
    package: Paket,
    csv_path: Path = PACKAGES_CSV
) -> None:
    """Memperbarui status paket pada CSV."""

    path = Path(csv_path)

    with path.open(
        "r",
        encoding="utf-8-sig",
        newline=""
    ) as file:

        reader = csv.DictReader(file)
        fieldnames = reader.fieldnames
        rows = list(reader)

    found = False

    for row in rows:
        if row["nomor_resi"].strip().upper() == package.nomor_resi:
            row["status"] = package.status
            found = True
            break

    if not found:
        raise ValueError(
            "Paket tidak ditemukan di CSV saat memperbarui status."
        )

    temporary_path = path.with_suffix(path.suffix + ".tmp")

    with temporary_path.open(
        "w",
        encoding="utf-8",
        newline=""
    ) as file:

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    temporary_path.replace(path)


def delete_package_from_csv(
    nomor_resi: str,
    csv_path: Path = PACKAGES_CSV
) -> bool:
    """Menghapus paket dari CSV agar tidak dimuat kembali."""

    path = Path(csv_path)

    with path.open(
        "r",
        encoding="utf-8-sig",
        newline=""
    ) as file:

        reader = csv.DictReader(file)
        fieldnames = reader.fieldnames
        rows = list(reader)

    filtered_rows = [
        row for row in rows
        if row["nomor_resi"].strip().upper() != nomor_resi.upper()
    ]

    if len(filtered_rows) == len(rows):
        return False

    temporary_path = path.with_suffix(path.suffix + ".tmp")

    with temporary_path.open(
        "w",
        encoding="utf-8",
        newline=""
    ) as file:

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(filtered_rows)

    temporary_path.replace(path)

    return True


def tampilkan_peta(graph) -> None:
    print("\n===== PETA KAMPUS: ADJACENCY LIST =====")

    for vertex in graph.vertices():

        daftar = ", ".join(
            f"{tujuan} ({jarak} m)"
            for tujuan, jarak in graph.neighbors(vertex).items()
        )

        print(f"{vertex}: {daftar}")


def main() -> None:
    # Inisialisasi seluruh struktur data.
    table = HashTable(
        capacity=8,
        max_load_factor=0.75
    )

    graph = load_graph_from_json(GRAPH_JSON)

    delivery_queue = DeliveryQueue()
    history = DeliveryHistory()

    # Memuat seluruh data paket dari CSV.
    jumlah_paket = load_packages(table)

    print("\n========== CAMPUSLOGIX ==========")
    print(f"Paket dimuat : {jumlah_paket}")
    print(f"Vertex graf  : {len(graph.vertices())}")
    print(f"Edge graf    : {len(graph.edges())}")
    print("Sistem siap digunakan.")

    while True:

        print("\n========== MENU UTAMA ==========")
        print("1. Cari paket dan rekomendasi rute BFS")
        print("2. Tambah paket baru")
        print("3. Masukkan paket ke antrean")
        print("4. Proses paket berikutnya")
        print("5. Tampilkan seluruh paket")
        print("6. Tampilkan statistik Hash Table")
        print("7. Tampilkan peta kampus")
        print(f"8. Jalankan DFS dari {START_VERTEX}")
        print("9. Tampilkan riwayat pengiriman")
        print("10. Hapus paket berdasarkan resi")
        print("0. Keluar")

        pilihan = input("Pilih menu: ").strip()

        # MENU 1: Cari paket dan rute menggunakan BFS.
        if pilihan == "1":

            resi = input("Masukkan nomor resi: ").strip().upper()
            package = table.search(resi)

            if package is None:
                print("Paket tidak ditemukan.")
                continue

            print("Indeks Hash:", table._hash(resi))
            package.tampilkan_info()

            result = bfs(
                graph,
                START_VERTEX,
                package.gedung_tujuan
            )

            if result is None:
                print("Gedung tujuan tidak ditemukan atau tidak terhubung.")

            else:
                print("Rute BFS:", " -> ".join(result["route"]))
                print("Jumlah transit:", result["transits"])
                print("Total jarak rute:", result["distance"], "meter")
                print(
                    "Catatan: BFS meminimalkan jumlah transit, "
                    "bukan jarak meter."
                )

        # MENU 2: Tambah paket baru.
        elif pilihan == "2":

            resi = input("Nomor resi baru: ").strip().upper()

            if table.search(resi) is not None:
                print("Nomor resi sudah terdaftar.")
                continue

            pengirim = input("Nama pengirim: ").strip()
            penerima = input("Nama penerima: ").strip()
            pilihan_tujuan = [
                vertex for vertex in graph.vertices()
                if vertex != START_VERTEX
            ]
            print("Pilihan tujuan:", " | ".join(pilihan_tujuan))
            tujuan_input = input("Nama gedung tujuan: ").strip()
            tujuan_lookup = {
                vertex.casefold(): vertex
                for vertex in pilihan_tujuan
            }
            tujuan = tujuan_lookup.get(tujuan_input.casefold())

            if tujuan is None:
                print("Nama gedung tidak valid. Pilih nama dari daftar.")
                continue

            try:
                berat = float(input("Berat paket (kg): "))

                package = Paket(
                    resi,
                    pengirim,
                    penerima,
                    tujuan,
                    berat
                )

                append_package_to_csv(package)

            except (ValueError, OSError) as error:
                print("Paket tidak dapat disimpan:", error)
                continue

            table.insert(resi, package)
            history.add(package, "Paket ditambahkan")

            print("Paket berhasil ditambahkan dan disimpan ke CSV.")

        # MENU 3: Masukkan paket ke antrean.
        elif pilihan == "3":

            resi = input(
                "Nomor resi yang akan diantrekan: "
            ).strip().upper()

            package = table.search(resi)

            if package is None:
                print("Paket tidak ditemukan.")

            elif package.status != "Dalam proses":
                print(
                    "Paket tidak dapat diantrekan karena "
                    "statusnya bukan Dalam proses."
                )

            elif delivery_queue.contains_resi(resi):
                print("Paket sudah berada di antrean.")

            else:
                delivery_queue.enqueue(package)
                package.status = "Dalam antrean"
                update_package_status_in_csv(package)

                history.add(package, "Masuk antrean pengiriman")

                print("Paket berhasil masuk antrean.")

        # MENU 4: Proses paket dari antrean.
        elif pilihan == "4":

            package = delivery_queue.dequeue()

            if package is None:
                print("Antrean kosong.")
                continue

            result = bfs(
                graph,
                START_VERTEX,
                package.gedung_tujuan
            )

            if result is None:
                package.status = "Dalam proses"
                update_package_status_in_csv(package)
                print(
                    "Rute tidak ditemukan. "
                    "Status paket dikembalikan ke Dalam proses."
                )

            else:
                print("Paket diproses:", package.nomor_resi)
                print("Rute:", " -> ".join(result["route"]))
                print("Jarak rute:", result["distance"], "meter")

                package.status = "Selesai"

                update_package_status_in_csv(package)

                history.add(package, "Paket selesai diantar")

                print(
                    "Status paket diperbarui menjadi Selesai "
                    "dan disimpan ke CSV."
                )

        # MENU 5: Tampilkan semua paket.
        elif pilihan == "5":

            print("\n===== DAFTAR PAKET =====")

            if table.size == 0:
                print("Belum ada data paket.")

            else:
                for _, package in table.all_items():
                    print(package)

        # MENU 6: Statistik Hash Table.
        elif pilihan == "6":

            stats = table.stats()

            print("\n===== STATISTIK HASH TABLE =====")
            print("Jumlah data :", stats["jumlah_data"])
            print("Kapasitas   :", stats["kapasitas"])
            print(f"Load factor : {stats['load_factor']:.3f}")
            print("Collision   :", stats["collision"])

        # MENU 7: Tampilkan peta.
        elif pilihan == "7":

            tampilkan_peta(graph)

        # MENU 8: Jalankan DFS.
        elif pilihan == "8":

            urutan = dfs(graph, START_VERTEX)

            print("Urutan DFS:", " -> ".join(urutan))
            print("Jumlah gedung terjangkau:", len(urutan))

        # MENU 9: Riwayat.
        elif pilihan == "9":

            history.show()

        # MENU 10: Hapus paket.
        elif pilihan == "10":

            resi = input(
                "Nomor resi yang akan dihapus: "
            ).strip().upper()

            package = table.search(resi)

            if package is None:
                print("Paket tidak ditemukan.")

            elif package.status == "Dalam antrean":
                print(
                    "Paket masih berada dalam antrean "
                    "dan tidak dapat dihapus."
                )

            else:
                if delete_package_from_csv(resi):
                    table.delete(resi)
                    print(
                        "Paket berhasil dihapus dari Hash Table dan CSV."
                    )
                else:
                    print("Paket tidak ditemukan di file CSV.")

        # MENU 0: Keluar.
        elif pilihan == "0":

            print("Terima kasih telah menggunakan CampusLogix.")
            break

        else:
            print("Pilihan tidak valid. Masukkan angka 0 sampai 10.")


if __name__ == "__main__":
    main()