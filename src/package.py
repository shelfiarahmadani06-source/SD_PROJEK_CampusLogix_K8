class Paket:
    """Menyimpan informasi satu paket logistik kampus."""

    def __init__(
        self,
        nomor_resi: str,
        pengirim: str,
        penerima: str,
        gedung_tujuan: str,
        berat: float,
        status: str = "Dalam proses",
    ):
        if not nomor_resi or not isinstance(nomor_resi, str):
            raise ValueError("Nomor resi wajib berupa teks dan tidak boleh kosong.")

        if not isinstance(berat, (int, float)) or berat <= 0:
            raise ValueError("Berat paket harus berupa angka lebih dari 0.")

        self.nomor_resi = nomor_resi.strip().upper()
        self.pengirim = pengirim.strip()
        self.penerima = penerima.strip()
        self.gedung_tujuan = gedung_tujuan.strip()
        self.berat = float(berat)
        self.status = status.strip()

    def tampilkan_info(self) -> None:
        print("\n===== INFORMASI PAKET =====")
        print(f"Nomor Resi : {self.nomor_resi}")
        print(f"Pengirim   : {self.pengirim}")
        print(f"Penerima   : {self.penerima}")
        print(f"Tujuan     : {self.gedung_tujuan}")
        print(f"Berat      : {self.berat:.2f} kg")
        print(f"Status     : {self.status}")

    def __str__(self) -> str:
        return (
            f"{self.nomor_resi} | {self.pengirim} -> {self.penerima} | "
            f"{self.gedung_tujuan} | {self.berat:.2f} kg | {self.status}"
        )