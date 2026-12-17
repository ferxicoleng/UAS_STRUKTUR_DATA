
from models.kurir import Kurir
from models.lokasi import Lokasi
from models.paket import Paket
from models.pelanggan import Pelanggan
from models.pengiriman import Pengiriman
from structures.array_paket import ArrayPaket
from structures.binary_search_tree import BinarySearchTree
from structures.graph import Graph
from structures.hash_table import HashTable
from structures.queue import Queue
from structures.stack import Stack


class AplikasiEkspedisi:
    def __init__(self):
        self.indeks_paket = BinarySearchTree()
        self.paket = ArrayPaket(
            indeks_paket=self.indeks_paket
        )
        self.pelanggan = HashTable()
        self.antrean = Queue()
        self.riwayat_undo = Stack()
        self.graph = Graph()
        self.lokasi = {}
        self.kurir = {}
        self.pengiriman = {}

    def tambah_pelanggan(self, pelanggan=None):
        try:
            if pelanggan is None:
                id_pelanggan = input("ID pelanggan: ")
                nama = input("Nama pelanggan: ")
                no_telepon = input("Nomor telepon: ")
                alamat = input("Alamat: ")

                pelanggan = Pelanggan(
                    id_pelanggan,
                    nama,
                    no_telepon,
                    alamat
                )

            if not isinstance(pelanggan, Pelanggan):
                raise ValueError("Data harus berupa objek Pelanggan.") 

            self.pelanggan.tambah(
                pelanggan.id_pelanggan,
                pelanggan
            )

            print("Pelanggan berhasil ditambahkan.")
            return pelanggan

        except ValueError as error:
            print(f"Gagal menambahkan pelanggan: {error}")
            return None
        
    def cari_pelanggan(self, id_pelanggan=None):
        if id_pelanggan is None:
            id_pelanggan = input("Masukkan ID pelanggan: ")

        try:
            pelanggan = self.pelanggan.cari(id_pelanggan)

            if pelanggan is None:
                print("Pelanggan tidak ditemukan.")
                return None

            print("\n=== DATA PELANGGAN ===")
            print(pelanggan)
            return pelanggan

        except ValueError as error:
            print(f"Input tidak valid: {error}")
            return None

    def hapus_pelanggan(self, id_pelanggan=None):
        if id_pelanggan is None:
            id_pelanggan = input(
                "Masukkan ID pelanggan yang akan dihapus: "
            )

        try:
            pelanggan = self.pelanggan.hapus(id_pelanggan)

            if pelanggan is None:
                print("Pelanggan tidak ditemukan.")
                return False

            print(
                f"Data pelanggan {pelanggan.id_pelanggan} "
                "berhasil dihapus."
            )
            return True

        except ValueError as error:
            print(f"Input tidak valid: {error}")
            return False
        
    def _hapus_undo_paket(self, paket):
        """Menghapus riwayat Undo satu paket tanpa mengubah urutan paket lain."""
        riwayat_tersisa = []
        jumlah_dihapus = 0

        while not self.riwayat_undo.is_empty():
            aksi = self.riwayat_undo.pop()
            if len(aksi) >= 2 and aksi[1] is paket:
                jumlah_dihapus += 1
            else:
                riwayat_tersisa.append(aksi)

        # Stack bersifat LIFO. Balik daftar saat memasukkan kembali agar
        # urutan aksi yang tersisa tetap sama seperti sebelumnya.
        for aksi in reversed(riwayat_tersisa):
            self.riwayat_undo.push(aksi)

        return jumlah_dihapus

    def tambah_paket(self):
        try:
            id_paket = input("ID paket: ")
            deskripsi = input("Deskripsi barang: ")
            berat = input("Berat (kg): ")
            tujuan = input("Tujuan: ")
            paket = Paket(id_paket, deskripsi, berat, tujuan)
            self.paket.tambah(paket)
            print("Paket berhasil ditambahkan.")
            return paket
        except ValueError as error:
            print(f"Input tidak valid: {error}")
            return None

    def tampilkan_paket(self):
        data = self.paket.tampilkan_semua()
        if not data:
            print("Belum ada data paket.")
            return
        for paket in data:
            print(paket)

    def cari_paket(self, id_paket=None):
        if id_paket is None:
            id_paket = input("Masukkan ID paket: ")
        paket = self.paket.cari(id_paket)
        if paket is not None:
            print(paket)
        else:
            print("Paket tidak ditemukan.")
        return paket

    def ubah_tujuan_paket(self, id_paket=None, tujuan_baru=None):
        if id_paket is None:
            id_paket = input("Masukkan ID paket: ")

        paket = self.paket.cari(id_paket)
        if paket is None:
            print("Paket tidak ditemukan.")
            return False

        if tujuan_baru is None:
            print(f"Tujuan saat ini: {paket.tujuan}")
            print(f"Status saat ini: {paket.status}")
            tujuan_baru = input("Masukkan tujuan baru: ")

        tujuan_lama = paket.tujuan
        try:
            berhasil = paket.ubah_tujuan(tujuan_baru)
            if not berhasil:
                print("Tujuan tidak berubah.")
                return False

            self.riwayat_undo.push(("ubah_tujuan", paket, tujuan_lama))
            print("Tujuan paket berhasil diperbarui.")
            print(f"Tujuan baru: {paket.tujuan}")
            print(f"Status sekarang: {paket.status}")
            return True
        except ValueError as error:
            print(f"Gagal mengubah tujuan: {error}")
            return False

    def hapus_paket(self, id_paket=None):
        """Penghapusan administratif; berbeda dari pembatalan pengiriman."""
        if id_paket is None:
            id_paket = input("ID paket yang dihapus secara administratif: ")

        paket = self.paket.cari(id_paket)
        if paket is None:
            print("Paket tidak ditemukan.")
            return False
        
        # Paket yang sudah memiliki pengiriman tidak boleh dihapus.
        pengiriman_terkait = any(
            data.paket is paket
            for data in self.pengiriman.values()
        )

        if pengiriman_terkait:
            print(
                "Paket tidak dapat dihapus karena "
                "sudah memiliki data pengiriman."
            )
            return False
        
        # Bersihkan referensi paket dari struktur data lain sebelum dihapus.
        self.antrean.hapus(paket)
        self._hapus_undo_paket(paket)
        self.paket.hapus(paket.id_paket)
        print(f"Data paket {paket.id_paket} berhasil dihapus secara administratif.")
        return True

    def masukkan_antrean(self, id_paket=None):
        if id_paket is None:
            id_paket = input("ID paket untuk antrean: ")

        paket = self.paket.cari(id_paket)
        if paket is None:
            print("Paket tidak ditemukan.")
            return False

        if any(item is paket for item in self.antrean.tampilkan()):
            print("Paket sudah berada dalam antrean.")
            return False

        if paket.status != Paket.CREATED:
            print("Hanya paket berstatus Created yang dapat masuk antrean.")
            return False

        status_lama = paket.status
        try:
            paket.ubah_status(Paket.WAITING)
            self.antrean.enqueue(paket)
            self.riwayat_undo.push(("masuk_antrean", paket, status_lama))
            print(f"Paket {paket.id_paket} masuk antrean.")
            print(f"Status: {paket.status}")
            return True
        except ValueError as error:
            print(f"Gagal memasukkan paket ke antrean: {error}")
            return False

    def proses_antrean(self):
        paket = self.antrean.dequeue()
        if paket is None:
            print("Antrean kosong.")
            return None

        if paket.status != Paket.WAITING:
            self.antrean.enqueue_depan(paket)
            print("Status paket tidak valid untuk proses penyortiran.")
            return None

        status_lama = paket.status
        try:
            paket.ubah_status(Paket.SORTING)
            self.riwayat_undo.push(("proses_antrean", paket, status_lama))
            print(f"Paket {paket.id_paket} masuk tahap penyortiran.")
            print(f"Status: {paket.status}")
            return paket
        except ValueError as error:
            self.antrean.enqueue_depan(paket)
            print(f"Gagal memproses paket: {error}")
            return None

    def batalkan_paket(self, id_paket=None):
        """Membatalkan pengiriman secara terminal, bukan menghapus datanya."""
        if id_paket is None:
            id_paket = input("ID paket yang akan dibatalkan: ")

        paket = self.paket.cari(id_paket)
        if paket is None:
            print("Paket tidak ditemukan.")
            return False

        transisi = Paket.TRANSISI_DIIZINKAN.get(paket.status, ())
        if Paket.CANCELLED not in transisi:
            print(
                f"Paket tidak dapat dibatalkan karena statusnya {paket.status}."
            )
            return False

        berada_di_antrean = any(
            item is paket for item in self.antrean.tampilkan()
        )

        # Status Waiting seharusnya selalu memiliki node di Queue.
        # Hentikan operasi jika kondisi struktur data tidak konsisten.
        if paket.status == Paket.WAITING and not berada_di_antrean:
            print("Pembatalan ditolak: paket berstatus Waiting tetapi tidak ada di antrean.")
            return False

        try:
            paket.batalkan()
            if berada_di_antrean:
                self.antrean.hapus(paket)

            jumlah_riwayat = self._hapus_undo_paket(paket)
            print(f"Paket {paket.id_paket} berhasil dibatalkan.")
            print("Data paket tetap tersimpan dengan status Cancelled.")
            print(f"Riwayat Undo paket ini yang dibuang: {jumlah_riwayat}.")
            return True
        except ValueError as error:
            print(f"Pembatalan gagal: {error}")
            return False

    def kirim_paket(self, id_paket=None):
        """Mengirim paket dari Sorting ke In Transit dan mengunci Undo-nya."""
        if id_paket is None:
            id_paket = input("ID paket yang akan dikirim: ")

        paket = self.paket.cari(id_paket)
        if paket is None:
            print("Paket tidak ditemukan.")
            return False

        try:
            berhasil = paket.ubah_status(Paket.IN_TRANSIT)
            if not berhasil:
                print("Status paket tidak berubah.")
                return False

            jumlah_riwayat = self._hapus_undo_paket(paket)
            print(f"Paket {paket.id_paket} berhasil dikirim.")
            print(f"Status: {paket.status}")
            print(
                "Undo untuk paket ini dikunci; Undo paket lain tetap tersedia. "
                f"({jumlah_riwayat} catatan dihapus.)"
            )
            return True
        except ValueError as error:
            print(f"Paket belum dapat dikirim: {error}")
            return False

    def tampilkan_antrean(self):
        data = self.antrean.tampilkan()
        if not data:
            print("Antrean kosong.")
            return data

        print("\n=== ANTREAN PAKET (FIFO) ===")
        for nomor, paket in enumerate(data, start=1):
            print(f"{nomor}. {paket.id_paket} | {paket.status}")
        return data

    def lihat_riwayat_status(self, id_paket=None):
        if id_paket is None:
            id_paket = input("Masukkan ID paket: ")

        paket = self.paket.cari(id_paket)
        if paket is None:
            print("Paket tidak ditemukan.")
            return None

        print(f"\n=== RIWAYAT STATUS {paket.id_paket} ===")
        riwayat = paket.riwayat_status.tampilkan()
        for nomor, status in enumerate(riwayat, start=1):
            print(f"{nomor}. {status}")
        print(f"\nStatus saat ini: {paket.status}")
        return riwayat

    def undo_perubahan(self):
        if self.riwayat_undo.is_empty():
            print("Tidak ada perubahan yang dapat di-Undo.")
            return False

        # Gunakan peek terlebih dahulu. Catatan baru di-pop setelah Undo sukses.
        aksi = self.riwayat_undo.peek()
        jenis_aksi = aksi[0]
        paket = aksi[1]

        if self.paket.cari(paket.id_paket) is not paket:
            self.riwayat_undo.pop()
            print("Undo dilewati: paket sudah tidak terdaftar.")
            return False

        try:
            if jenis_aksi == "masuk_antrean":
                status_lama = aksi[2]
                if not self.antrean.hapus(paket):
                    raise ValueError("Paket tidak ditemukan di antrean.")
                paket.pulihkan_status(status_lama)
                print(f"Undo berhasil: {paket.id_paket} dikeluarkan dari antrean.")

            elif jenis_aksi == "proses_antrean":
                status_lama = aksi[2]
                if any(item is paket for item in self.antrean.tampilkan()):
                    raise ValueError("Paket sudah berada di antrean.")
                paket.pulihkan_status(status_lama)
                self.antrean.enqueue_depan(paket)
                print(
                    f"Undo berhasil: {paket.id_paket} dikembalikan ke depan antrean."
                )

            elif jenis_aksi == "ubah_tujuan":
                tujuan_lama = aksi[2]
                paket.pulihkan_tujuan(tujuan_lama)
                print(
                    f"Undo berhasil: tujuan {paket.id_paket} dikembalikan "
                    f"ke {paket.tujuan}."
                )

            else:
                raise ValueError(f"Jenis aksi Undo tidak dikenal: {jenis_aksi}.")

            self.riwayat_undo.pop()
            print(f"Status sekarang: {paket.status}")
            return True

        except ValueError as error:
            print(f"Undo gagal: {error}")
            return False

    def daftarkan_lokasi(self, lokasi):
        if not isinstance(lokasi, Lokasi):
            raise ValueError("Data harus berupa objek Lokasi.")

        if lokasi.id_lokasi in self.lokasi:
            raise ValueError("ID lokasi sudah terdaftar.")

        if self.graph.tambah_lokasi(lokasi.nama_lokasi) is False:
            raise ValueError("Nama lokasi sudah terdaftar.")

        self.lokasi[lokasi.id_lokasi] = lokasi
        return True

    def hubungkan_lokasi(self, id_lokasi1, id_lokasi2):
        if (
            not isinstance(id_lokasi1, str)
            or not id_lokasi1.strip()
            or not isinstance(id_lokasi2, str)
            or not id_lokasi2.strip()
        ):
            raise ValueError("ID lokasi tidak valid.")

        id_lokasi1 = id_lokasi1.strip().upper()
        id_lokasi2 = id_lokasi2.strip().upper()

        if id_lokasi1 not in self.lokasi:
            raise ValueError("Lokasi pertama tidak ditemukan.")

        if id_lokasi2 not in self.lokasi:
            raise ValueError("Lokasi kedua tidak ditemukan.")

        lokasi1 = self.lokasi[id_lokasi1]
        lokasi2 = self.lokasi[id_lokasi2]

        return self.graph.tambah_jalur(
            lokasi1.nama_lokasi,
            lokasi2.nama_lokasi
        )

    def daftarkan_kurir(self, kurir):
        if not isinstance(kurir, Kurir):
            raise ValueError("Data harus berupa objek Kurir.")

        if kurir.id_kurir in self.kurir:
            raise ValueError("ID kurir sudah terdaftar.")

        self.kurir[kurir.id_kurir] = kurir
        return True

    def buat_pengiriman(
    self,
    id_pengiriman,
    id_paket,
    id_lokasi_asal,
    id_kurir=None
):
        if not isinstance(id_pengiriman, str) or not id_pengiriman.strip():
            raise ValueError("ID pengiriman tidak boleh kosong.")

        if not isinstance(id_lokasi_asal, str) or not id_lokasi_asal.strip():
            raise ValueError("ID lokasi asal tidak boleh kosong.")

        id_pengiriman = id_pengiriman.strip().upper()
        id_lokasi_asal = id_lokasi_asal.strip().upper()

        if id_pengiriman in self.pengiriman:
            raise ValueError("ID pengiriman sudah terdaftar.")

        paket = self.paket.cari(id_paket)

        if paket is None:
            raise ValueError("Paket tidak ditemukan.")

        lokasi_asal = self.lokasi.get(id_lokasi_asal)

        if lokasi_asal is None:
            raise ValueError("Lokasi asal tidak ditemukan.")

        lokasi_tujuan = next(
            (
                lokasi
                for lokasi in self.lokasi.values()
                if lokasi.nama_lokasi == paket.tujuan.strip().upper()
            ),
            None
        )

        if lokasi_tujuan is None:
            raise ValueError("Lokasi tujuan paket belum terdaftar.")

        kurir = None

        if id_kurir is not None:
            if not isinstance(id_kurir, str) or not id_kurir.strip():
                raise ValueError("ID kurir tidak valid.")

            kurir = self.kurir.get(id_kurir.strip().upper())

            if kurir is None:
                raise ValueError("Kurir tidak ditemukan.")

        rute = self.graph.rute_terpendek(
            lokasi_asal.nama_lokasi,
            lokasi_tujuan.nama_lokasi
        )

        if rute is None:
            raise ValueError(
                "Tidak ditemukan jalur antara lokasi asal dan tujuan."
            )

        pengiriman = Pengiriman(
            id_pengiriman,
            paket,
            lokasi_asal,
            lokasi_tujuan,
            kurir,
            rute
        )

        self.pengiriman[id_pengiriman] = pengiriman

        return pengiriman
    
    def cari_pengiriman(self, id_pengiriman):
        if not isinstance(id_pengiriman, str) or not id_pengiriman.strip():
            raise ValueError("ID pengiriman tidak boleh kosong.")

        return self.pengiriman.get(id_pengiriman.strip().upper())

    def tampilkan_pengiriman(self):
        if not self.pengiriman:
            print("Belum ada data pengiriman.")
            return []

        for pengiriman in self.pengiriman.values():
            print(pengiriman)
            print("-" * 40)

        return list(self.pengiriman.values())

    def jalankan(self):
        while True:
            print("\n=== SISTEM MANAJEMEN EKSPEDISI ===")
            print("1. Tambah paket")
            print("2. Tampilkan semua paket")
            print("3. Cari paket")
            print("4. Ubah tujuan paket")
            print("5. Hapus data paket (administratif)")
            print("6. Masukkan paket ke antrean")
            print("7. Proses antrean berikutnya")
            print("8. Lihat riwayat status paket")
            print("9. Batalkan paket")
            print("10. Lihat antrean paket")
            print("11. Kirim paket (Sorting ke In Transit)")
            print("12. Undo perubahan terakhir")
            print("13. Tambah pelanggan")
            print("14. Cari pelanggan")
            print("15. Hapus data pelanggan")
            print("15. Hapus data pelanggan")
            print("16. Daftarkan lokasi")
            print("17. Hubungkan dua lokasi")
            print("18. Daftarkan kurir")
            print("19. Buat data pengiriman")
            print("20. Tampilkan data pengiriman")
            print("0. Keluar")

            pilihan = input("Pilih menu: ").strip()

            if pilihan == "1":
                self.tambah_paket()
            elif pilihan == "2":
                self.tampilkan_paket()
            elif pilihan == "3":
                self.cari_paket()
            elif pilihan == "4":
                self.ubah_tujuan_paket()
            elif pilihan == "5":
                self.hapus_paket()
            elif pilihan == "6":
                self.masukkan_antrean()
            elif pilihan == "7":
                self.proses_antrean()
            elif pilihan == "8":
                self.lihat_riwayat_status()
            elif pilihan == "9":
                self.batalkan_paket()
            elif pilihan == "10":
                self.tampilkan_antrean()
            elif pilihan == "11":
                self.kirim_paket()
            elif pilihan == "12":
                self.undo_perubahan()
            elif pilihan == "13":
                self.tambah_pelanggan()
            elif pilihan == "14":
                self.cari_pelanggan()
            elif pilihan == "15":
                self.hapus_pelanggan()
            
            elif pilihan == "16":
                try:
                    lokasi = Lokasi(
                        input("ID lokasi: "),
                        input("Nama lokasi: "),
                        input("Alamat lokasi: ")
                    )

                    self.daftarkan_lokasi(lokasi)
                    print("Lokasi berhasil didaftarkan.")

                except ValueError as error:
                    print(f"Gagal mendaftarkan lokasi: {error}")

            elif pilihan == "17":
                try:
                    id_lokasi1 = input("ID lokasi pertama: ")
                    id_lokasi2 = input("ID lokasi kedua: ")

                    berhasil = self.hubungkan_lokasi(
                        id_lokasi1,
                        id_lokasi2
                    )

                    if berhasil:
                        print("Jalur antarlokasi berhasil ditambahkan.")
                    else:
                        print("Jalur tersebut sudah terdaftar.")

                except ValueError as error:
                    print(f"Gagal menghubungkan lokasi: {error}")

            elif pilihan == "18":
                try:
                    kurir = Kurir(
                        input("ID kurir: "),
                        input("Nama kurir: "),
                        input("Nomor telepon: "),
                        input("Wilayah tugas: ")
                    )

                    self.daftarkan_kurir(kurir)
                    print("Kurir berhasil didaftarkan.")

                except ValueError as error:
                    print(f"Gagal mendaftarkan kurir: {error}")

            elif pilihan == "19":
                try:
                    id_pengiriman = input("ID pengiriman: ")
                    id_paket = input("ID paket: ")
                    id_lokasi_asal = input("ID lokasi asal: ")
                    id_kurir = input(
                        "ID kurir (kosongkan jika belum ditentukan): "
                    ).strip()

                    pengiriman = self.buat_pengiriman(
                        id_pengiriman,
                        id_paket,
                        id_lokasi_asal,
                        id_kurir if id_kurir else None
                    )

                    print("\nPengiriman berhasil dibuat.")
                    print(pengiriman)

                except ValueError as error:
                    print(f"Gagal membuat pengiriman: {error}")

            elif pilihan == "20":
                self.tampilkan_pengiriman()

            elif pilihan == "0":
                print("Program selesai.")
                break
            else:
                print("Pilihan menu tidak valid.")


if __name__ == "__main__":
    AplikasiEkspedisi().jalankan() 