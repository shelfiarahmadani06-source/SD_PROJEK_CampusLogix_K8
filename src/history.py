from datetime import datetime


class DeliveryHistory:
    """Menyimpan riwayat aktivitas pengiriman selama aplikasi berjalan."""

    def __init__(self):
        self.records = []

    def add(self, package, activity: str) -> None:
        self.records.append({
            "waktu": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "resi": package.nomor_resi,
            "aktivitas": activity,
            "status": package.status,
        })

    def show(self) -> None:
        if not self.records:
            print("Belum ada riwayat pengiriman.")
            return

        for nomor, record in enumerate(self.records, start=1):
            print(
                f"{nomor}. [{record['waktu']}] "
                f"{record['resi']} | "
                f"{record['aktivitas']} | "
                f"Status: {record['status']}"
            )