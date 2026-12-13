from models.paket import Paket
from models.lokasi import Lokasi
from models.kurir import Kurir


class Pengiriman:
    """Merepresentasikan proses pengiriman sebuah paket."""

    def __init__(
        self,
        id_pengiriman,
        paket,
        lokasi_asal,
        lokasi_tujuan,
        kurir=None,
        rute=None
    ):
        if not isinstance(id_pengiriman, str) or not id_pengiriman.strip():
            raise ValueError("ID pengiriman tidak boleh kosong.")

        if not isinstance(paket, Paket):
            raise ValueError("Data pengiriman harus memiliki objek Paket.")

        if not isinstance(lokasi_asal, Lokasi):
            raise ValueError("Lokasi asal harus berupa objek Lokasi.")

        if not isinstance(lokasi_tujuan, Lokasi):
            raise ValueError("Lokasi tujuan harus berupa objek Lokasi.")

        if lokasi_asal.id_lokasi == lokasi_tujuan.id_lokasi:
            raise ValueError("Lokasi asal dan tujuan tidak boleh sama.")

        if kurir is not None and not isinstance(kurir, Kurir):
            raise ValueError("Kurir harus berupa objek Kurir.")

        self.id_pengiriman = id_pengiriman.strip().upper()
        self.paket = paket
        self.lokasi_asal = lokasi_asal
        self.lokasi_tujuan = lokasi_tujuan
        self.kurir = kurir

        self.rute = []
        if rute is not None:
            self.atur_rute(rute)

    def atur_rute(self, rute):
        """Menyimpan rute hasil penelusuran Graph."""

        if not isinstance(rute, list) or len(rute) < 2:
            raise ValueError("Rute harus berupa list dengan minimal dua lokasi.")

        if any(
            not isinstance(lokasi, str) or not lokasi.strip()
            for lokasi in rute
        ):
            raise ValueError("Setiap lokasi dalam rute harus berupa teks.")

        rute_bersih = [lokasi.strip().upper() for lokasi in rute]

        if rute_bersih[0] != self.lokasi_asal.nama_lokasi:
            raise ValueError("Rute tidak dimulai dari lokasi asal.")

        if rute_bersih[-1] != self.lokasi_tujuan.nama_lokasi:
            raise ValueError("Rute tidak berakhir di lokasi tujuan.")

        self.rute = rute_bersih
        return True

    def __str__(self):
        nama_kurir = self.kurir.nama if self.kurir else "Belum ditugaskan"
        rute = " -> ".join(self.rute) if self.rute else "Belum ditentukan"

        return (
            f"ID Pengiriman : {self.id_pengiriman}\n"
            f"ID Paket      : {self.paket.id_paket}\n"
            f"Asal          : {self.lokasi_asal.nama_lokasi}\n"
            f"Tujuan        : {self.lokasi_tujuan.nama_lokasi}\n"
            f"Kurir         : {nama_kurir}\n"
            f"Rute          : {rute}\n"
            f"Status Paket  : {self.paket.status}"
        )