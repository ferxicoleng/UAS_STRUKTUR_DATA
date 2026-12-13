
from collections import deque

class Graph:
    """Graph tidak berarah menggunakan Adjacency List."""

    def __init__(self):
        self.adjacency_list = {}
        self._adjacency_set = {}

    def _validasi_nama(self, nama):
        if not isinstance(nama, str) or not nama.strip():
            raise ValueError("Nama lokasi harus berupa teks dan tidak boleh kosong.")

        return nama.strip().upper()

    def tambah_lokasi(self, nama_lokasi):
        """Menambahkan simpul lokasi baru."""
        nama_lokasi = self._validasi_nama(nama_lokasi)

        if nama_lokasi in self.adjacency_list:
            return False

        self.adjacency_list[nama_lokasi] = []
        self._adjacency_set[nama_lokasi] = set()
        return True

    def tambah_jalur(self, lokasi1, lokasi2):
        """Menghubungkan dua lokasi secara dua arah."""
        lokasi1 = self._validasi_nama(lokasi1)
        lokasi2 = self._validasi_nama(lokasi2)

        if lokasi1 not in self.adjacency_list:
            raise ValueError(f"Lokasi {lokasi1} tidak ditemukan.")

        if lokasi2 not in self.adjacency_list:
            raise ValueError(f"Lokasi {lokasi2} tidak ditemukan.")

        if lokasi1 == lokasi2:
            raise ValueError("Lokasi tidak dapat terhubung dengan dirinya sendiri.")

        # Pemeriksaan duplikasi menggunakan Set.
        if lokasi2 in self._adjacency_set[lokasi1]:
            return False

        # Simpan ke adjacency list.
        self.adjacency_list[lokasi1].append(lokasi2)
        self.adjacency_list[lokasi2].append(lokasi1)

        # Sinkronkan adjacency set.
        self._adjacency_set[lokasi1].add(lokasi2)
        self._adjacency_set[lokasi2].add(lokasi1)

        return True

    def hapus_jalur(self, lokasi1, lokasi2):
        """Menghapus hubungan dua arah antara dua lokasi."""
        lokasi1 = self._validasi_nama(lokasi1)
        lokasi2 = self._validasi_nama(lokasi2)

        if lokasi1 not in self.adjacency_list:
            raise ValueError(f"Lokasi {lokasi1} tidak ditemukan.")

        if lokasi2 not in self.adjacency_list:
            raise ValueError(f"Lokasi {lokasi2} tidak ditemukan.")

        if lokasi2 not in self._adjacency_set[lokasi1]:
            return False

        self.adjacency_list[lokasi1].remove(lokasi2)
        self.adjacency_list[lokasi2].remove(lokasi1)

        self._adjacency_set[lokasi1].remove(lokasi2)
        self._adjacency_set[lokasi2].remove(lokasi1)

        return True

    def hapus_lokasi(self, nama_lokasi):
        """Menghapus lokasi beserta seluruh jalurnya."""
        nama_lokasi = self._validasi_nama(nama_lokasi)

        if nama_lokasi not in self.adjacency_list:
            return False

        for tetangga in self.adjacency_list[nama_lokasi]:
            self.adjacency_list[tetangga].remove(nama_lokasi)
            self._adjacency_set[tetangga].remove(nama_lokasi)

        del self.adjacency_list[nama_lokasi]
        del self._adjacency_set[nama_lokasi]

        return True

    def tetangga(self, nama_lokasi):
        """Mengembalikan daftar lokasi yang terhubung."""
        nama_lokasi = self._validasi_nama(nama_lokasi)

        if nama_lokasi not in self.adjacency_list:
            raise ValueError(f"Lokasi {nama_lokasi} tidak ditemukan.")

        return self.adjacency_list[nama_lokasi].copy()

    def tampilkan_graph(self):
        """Mengembalikan salinan seluruh adjacency list."""
        return {
            lokasi: daftar_tetangga.copy()
            for lokasi, daftar_tetangga in self.adjacency_list.items()
        }

    def __len__(self):
        return len(self.adjacency_list)
    
    
    def bfs(self, lokasi_awal):
        """Menelusuri graph menggunakan Breadth-First Search."""
        lokasi_awal = self._validasi_nama(lokasi_awal)

        if lokasi_awal not in self.adjacency_list:
            raise ValueError(f"Lokasi {lokasi_awal} tidak ditemukan.")

        dikunjungi = set()
        antrean = deque([lokasi_awal])
        hasil = []

        dikunjungi.add(lokasi_awal)

        while antrean:
            lokasi = antrean.popleft()
            hasil.append(lokasi)

            for tetangga in self.adjacency_list[lokasi]:
                if tetangga not in dikunjungi:
                    dikunjungi.add(tetangga)
                    antrean.append(tetangga)

        return hasil


    def dfs(self, lokasi_awal):
        """Menelusuri graph menggunakan Depth-First Search."""
        lokasi_awal = self._validasi_nama(lokasi_awal)

        if lokasi_awal not in self.adjacency_list:
            raise ValueError(f"Lokasi {lokasi_awal} tidak ditemukan.")

        dikunjungi = set()
        tumpukan = [lokasi_awal]
        hasil = []

        while tumpukan:
            lokasi = tumpukan.pop()

            if lokasi in dikunjungi:
                continue

            dikunjungi.add(lokasi)
            hasil.append(lokasi)

            # Dibalik agar urutan kunjungan mengikuti adjacency list.
            for tetangga in reversed(self.adjacency_list[lokasi]):
                if tetangga not in dikunjungi:
                    tumpukan.append(tetangga)

        return hasil

    def rute_terpendek(self, lokasi_awal, lokasi_tujuan):
        """Mencari jalur terpendek menggunakan BFS."""

        lokasi_awal = self._validasi_nama(lokasi_awal)
        lokasi_tujuan = self._validasi_nama(lokasi_tujuan)

        if lokasi_awal not in self.adjacency_list:
            raise ValueError(f"Lokasi {lokasi_awal} tidak ditemukan.")

        if lokasi_tujuan not in self.adjacency_list:
            raise ValueError(f"Lokasi {lokasi_tujuan} tidak ditemukan.")

        antrean = deque([lokasi_awal])
        dikunjungi = {lokasi_awal}
        parent = {lokasi_awal: None}

        while antrean:
            lokasi = antrean.popleft()

            if lokasi == lokasi_tujuan:
                break

            for tetangga in self.adjacency_list[lokasi]:
                if tetangga not in dikunjungi:
                    dikunjungi.add(tetangga)
                    parent[tetangga] = lokasi
                    antrean.append(tetangga)

        if lokasi_tujuan not in parent:
            return None

        rute = []
        lokasi = lokasi_tujuan

        while lokasi is not None:
            rute.append(lokasi)
            lokasi = parent[lokasi]

        rute.reverse()
        return rute