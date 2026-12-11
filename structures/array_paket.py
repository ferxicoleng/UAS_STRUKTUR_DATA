class ArrayPaket:
    """Array dinamis sederhana untuk menyimpan objek Paket."""


    def __init__(self, kapasitas_awal=4):
        self._data = [None] * kapasitas_awal
        self._ukuran = 0


    def __len__(self):
        return self._ukuran


    def perbesar_kapasitas(self):
        data_baru = [None] * (len(self._data) * 2)
        for i in range(self._ukuran):
            data_baru[i] = self._data[i]
        self._data = data_baru


    def tambah(self, paket):
        if self.cari(paket.id_paket) is not None:
            raise ValueError("ID paket sudah terdaftar.")
        if self._ukuran == len(self._data):
            self.perbesar_kapasitas()
        self._data[self._ukuran] = paket
        self._ukuran += 1


    def cari(self, id_paket):
        if not isinstance(id_paket, str):
            return None
        id_paket = id_paket.strip().upper()
        for i in range(self._ukuran):
            if self._data[i].id_paket == id_paket:
                return self._data[i]
        return None


    def hapus(self, id_paket):
        for i in range(self._ukuran):
            if self._data[i].id_paket == id_paket.strip().upper():
                paket_dihapus = self._data[i]
                for j in range(i, self._ukuran - 1):
                    self._data[j] = self._data[j + 1]
                self._ukuran -= 1
                self._data[self._ukuran] = None
                return paket_dihapus
        return None

    def tampilkan_semua(self):
        hasil = []
        for i in range(self._ukuran):
            hasil.append(self._data[i])
        return hasil
