
import math
from structures.linked_list import LinkedList


class HashTable:
    """Hash Table menggunakan Separate Chaining dengan Linked List."""

    def __init__(self, kapasitas_awal=8, batas_load_factor=0.75):
        # Validasi kapasitas awal
        if (
            not isinstance(kapasitas_awal, int)
            or isinstance(kapasitas_awal, bool)
            or kapasitas_awal <= 0
        ):
            raise ValueError("Kapasitas awal harus berupa bilangan bulat positif.")

        # Validasi batas load factor
        if (
            isinstance(batas_load_factor, bool)
            or not isinstance(batas_load_factor, (int, float))
            or not math.isfinite(batas_load_factor)
            or not 0 < batas_load_factor <= 1
        ):
            raise ValueError("Batas load factor harus lebih dari 0 dan maksimal 1.")

        self._kapasitas = kapasitas_awal
        self._batas_load_factor = float(batas_load_factor)

        # Setiap indeks memiliki Linked List masing-masing
        self._buckets = [
            LinkedList() for _ in range(self._kapasitas)
        ]

        self._ukuran = 0

    @staticmethod
    def _normalisasi_key(key):
        """Memastikan key berupa teks dan mengubahnya menjadi huruf kapital."""
        if not isinstance(key, str) or not key.strip():
            raise ValueError("ID pelanggan tidak boleh kosong.")

        return key.strip().upper()

    def _indeks(self, key):
        """Menghitung indeks menggunakan polynomial hashing."""
        nilai_hash = 0

        for karakter in key:
            nilai_hash = (
                nilai_hash * 31 + ord(karakter)
            ) % self._kapasitas

        return nilai_hash

    def __len__(self):
        return self._ukuran

    @property
    def kapasitas(self):
        return self._kapasitas

    def load_factor(self):
        """Menghitung perbandingan jumlah data dengan kapasitas tabel."""
        return self._ukuran / self._kapasitas

    def tambah(self, key, value):
        """Menyimpan data baru berdasarkan key."""
        key = self._normalisasi_key(key)

        if value is None:
            raise ValueError("Data pelanggan tidak boleh None.")

        indeks = self._indeks(key)
        bucket = self._buckets[indeks]

        # Memeriksa apakah key sudah terdaftar
        current = bucket.head

        while current is not None:
            if current.data[0] == key:
                raise ValueError("ID pelanggan sudah terdaftar.")

            current = current.next

        # Menyimpan pasangan key dan value
        bucket.tambah_akhir((key, value))
        self._ukuran += 1

        # Memperbesar tabel jika load factor melewati batas
        if self.load_factor() > self._batas_load_factor:
            self.resize()

        return True

    def cari(self, key):
        """Mencari value berdasarkan key."""
        key = self._normalisasi_key(key)

        indeks = self._indeks(key)
        current = self._buckets[indeks].head

        while current is not None:
            if current.data[0] == key:
                return current.data[1]

            current = current.next

        return None

    def hapus(self, key):
        """Menghapus data berdasarkan key."""
        key = self._normalisasi_key(key)

        indeks = self._indeks(key)
        bucket = self._buckets[indeks]

        current = bucket.head

        while current is not None:
            if current.data[0] == key:
                data_dihapus = current.data

                bucket.hapus(data_dihapus)
                self._ukuran -= 1

                return data_dihapus[1]

            current = current.next

        return None

    def resize(self):
        """Menggandakan kapasitas dan memindahkan ulang seluruh data."""
        buckets_lama = self._buckets

        self._kapasitas *= 2

        self._buckets = [
            LinkedList() for _ in range(self._kapasitas)
        ]

        # Memasukkan ulang data menggunakan kapasitas baru
        for bucket in buckets_lama:
            current = bucket.head

            while current is not None:
                key, value = current.data

                indeks_baru = self._indeks(key)
                self._buckets[indeks_baru].tambah_akhir(
                    (key, value)
                )

                current = current.next
