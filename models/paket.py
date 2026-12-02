class Paket:
    """Entitas paket dalam sistem ekspedisi."""

    def __init__(self, id_paket, deskripsi, berat, tujuan, status="Menunggu"):
        if not id_paket.strip():
            raise ValueError("ID paket tidak boleh kosong.")
        if berat <= 0:
            raise ValueError("Berat harus lebih dari 0 kg.")
        self.id_paket = id_paket.strip().upper()
        self.deskripsi = deskripsi.strip()
        self.berat = float(berat)
        self.tujuan = tujuan.strip()
        self.status = status

    def ubah_status(self, status_baru):
        self.status = status_baru
    
    def ubah_tujuan(self, tujuan_baru):
        tujuan_baru = tujuan_baru.strip()
        if not tujuan_baru:
            raise ValueError("Tujuan tidak boleh kosong mas.")
        self.tujuan=tujuan_baru
        
    def __str__(self):
        return (f"{self.id_paket} | {self.deskripsi} | {self.berat:g} kg | "
                f"Tujuan: {self.tujuan} | Status: {self.status}")
