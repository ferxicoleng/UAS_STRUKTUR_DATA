
class ArrayPaket:
    """Array dinamis untuk menyimpan objek Paket dan menyinkronkan BST."""

    def __init__(self, kapasitas_awal=4, indeks_paket=None):
        self._data = [None] * kapasitas_awal
        self._ukuran = 0
        self._indeks_paket = indeks_paket

    def __len__(self):
        return self._ukuran

    def perbesar_kapasitas(self):
        data_baru = [None] * (len(self._data) * 2)

        for i in range(self._ukuran):
            data_baru[i] = self._data[i]

        self._data = data_baru

    def tambah(self, paket):
        if paket is None or not hasattr(paket, "id_paket"):
            raise ValueError("Data harus berupa objek Paket.")

        if self.cari(paket.id_paket) is not None:
            raise ValueError("ID paket sudah terdaftar.")

        if self._ukuran == len(self._data):
            self.perbesar_kapasitas()

        self._data[self._ukuran] = paket
        self._ukuran += 1

        # Perbarui indeks BST setelah paket masuk ke Array.
        if self._indeks_paket is not None:
            try:
                self._indeks_paket.insert(paket)
            except Exception:
                # Rollback jika pemasukan ke BST gagal.
                self._ukuran -= 1
                self._data[self._ukuran] = None
                raise

        return True

    def cari(self, id_paket):
        if self._indeks_paket is not None:
            return self._indeks_paket.search(id_paket)

        if not isinstance(id_paket, str) or not id_paket.strip():
            raise ValueError("ID paket tidak boleh kosong.")

        id_paket = id_paket.strip().upper()

        for i in range(self._ukuran):
            if self._data[i].id_paket == id_paket:
                return self._data[i]

        return None

    def hapus(self, id_paket):
        paket_dihapus = self.cari(id_paket)

        if paket_dihapus is None:
            return None

        # Hapus dari BST terlebih dahulu.
        if self._indeks_paket is not None:
            berhasil = self._indeks_paket.delete(
                paket_dihapus.id_paket
            )

            if not berhasil:
                raise RuntimeError(
                    "Gagal menghapus paket dari indeks BST."
                )

        # Hapus objek yang sama dari Array.
        for i in range(self._ukuran):
            if self._data[i] is paket_dihapus:
                for j in range(i, self._ukuran - 1):
                    self._data[j] = self._data[j + 1]

                self._ukuran -= 1
                self._data[self._ukuran] = None

                return paket_dihapus

        # Pemulihan indeks jika objek tidak ditemukan di Array.
        if self._indeks_paket is not None:
            self._indeks_paket.insert(paket_dihapus)

        raise RuntimeError(
            "Paket ditemukan di BST tetapi tidak ditemukan di Array."
        )

    def tampilkan_semua(self):
        hasil = []

        for i in range(self._ukuran):
            hasil.append(self._data[i])

        return hasil
