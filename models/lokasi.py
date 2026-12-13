class Lokasi:
    """Merepresentasikan lokasi dalam jaringan pengiriman."""

    def __init__(self, id_lokasi, nama_lokasi, alamat):
        if not isinstance(id_lokasi, str) or not id_lokasi.strip():
            raise ValueError("ID lokasi tidak boleh kosong.")

        if not isinstance(nama_lokasi, str) or not nama_lokasi.strip():
            raise ValueError("Nama lokasi tidak boleh kosong.")

        if not isinstance(alamat, str) or not alamat.strip():
            raise ValueError("Alamat lokasi tidak boleh kosong.")

        self.id_lokasi = id_lokasi.strip().upper()
        self.nama_lokasi = nama_lokasi.strip().upper()
        self.alamat = alamat.strip()

    def __str__(self):
        return (
            f"ID Lokasi : {self.id_lokasi}\n"
            f"Nama      : {self.nama_lokasi}\n"
            f"Alamat    : {self.alamat}"
        )