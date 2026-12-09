from structures.linked_list import LinkedList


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
        self.riwayat_status = LinkedList()
        self.riwayat_status.tambah_akhir(self.status)
         
    def ubah_status(self, status_baru):
        status_baru = status_baru.strip()
        if not status_baru:
            raise ValueError("Status tidak boleh kosong.")
        if status_baru == self.status:
            return False
        self.status = status_baru
        self.riwayat_status.tambah_akhir(status_baru)
        return True
    
    def ubah_tujuan(self, tujuan_baru):
        tujuan_baru = tujuan_baru.strip()

        if not tujuan_baru:
            raise ValueError("Tujuan tidak boleh kosong.")
        if tujuan_baru == self.tujuan:
            return False
        if self.status in ("Dalam Pengiriman", "Selesai"):
            raise ValueError(
                f"Tujuan tidak dapat diubah karena paket berstatus {self.status}.")
        self.tujuan = tujuan_baru
        self.ubah_status("Diproses")
        return True
    
    def pulihkan_tujuan(self, tujuan_lama, status_lama):
        #Mengembalikan tujuan dan status saat membatalkan perubahan.
        self.tujuan = tujuan_lama
        self.ubah_status(status_lama)

    def __str__(self):
        return (f"{self.id_paket} | {self.deskripsi} | {self.berat:g} kg | "
                f"Tujuan: {self.tujuan} | Status: {self.status}")
