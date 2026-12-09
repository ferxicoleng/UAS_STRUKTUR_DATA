from models.paket import Paket
from structures.array_paket import ArrayPaket
from structures.queue import Queue


class AplikasiEkspedisi:
    def __init__(self):
        self.paket = ArrayPaket()
        self.antrean = Queue()

    def tambah_paket(self):
        try:
            id_paket = input("ID paket: ")
            deskripsi = input("Deskripsi barang: ")
            berat = float(input("Berat (kg): "))
            tujuan = input("Tujuan: ")
            paket = Paket(id_paket, deskripsi, berat, tujuan)
            self.paket.tambah(paket)
            print("Paket berhasil ditambahkan.")
        except ValueError as error:
            print(f"Input tidak valid: {error}")

    def tampilkan_paket(self):
        data = self.paket.tampilkan_semua()
        if not data:
            print("Belum ada data paket.")
            return
        for paket in data:
            print(paket)

    def cari_paket(self):
        id_paket = input("Masukkan ID paket: ")
        paket = self.paket.cari(id_paket)
        if paket:
            print(paket)
        else:
            print("Paket tidak ditemukan")

    def ubah_tujuan_paket(self):
        id_paket = input("Masukkan ID paket: ")
        paket = self.paket.cari(id_paket)
        if paket is None:
            print("Paket tidak ditemukan")
            return
        print(f"Tujuan saat ini: {paket.tujuan}")
        tujuan_baru = input("Masukkan tujuan baru : ")
        try:
            paket.ubah_tujuan(tujuan_baru)
            print("Tujuan paket berhasil diperbarui.")
        except ValueError as error:
            print(f"Gagal mengubah tujuan: {error}")

    def hapus_paket(self):
        id_paket = input("ID paket yang dihapus: ")
        paket = self.paket.hapus(id_paket)
        if paket:
            print(f"Paket {id_paket} berhasil dihapus.")
        else:
            print("Paket tidak ditemukan.")

    def masukkan_antrean(self):
        id_paket = input("ID paket untuk antrean: ").strip().upper()
        paket = self.paket.cari(id_paket)
        if paket is None:
            print("Paket tidak ditemukan.")
            return
        # Cegah paket yang sama masuk antrean lebih dari sekali.
        if paket in self.antrean.tampilkan():
            print("Paket sudah berada dalam antrean.")
            return
        # Hanya paket Menunggu atau Diproses yang boleh masuk antrean.
        if paket.status not in ("Menunggu", "Diproses"):
            print(f"Paket tidak dapat diantrekan karena statusnya {paket.status}.")
            return
        if paket.status == "Menunggu":
            paket.ubah_status("Diproses")
        self.antrean.enqueue(paket)
        print(f"Paket {paket.id_paket} berhasil masuk antrean.")
        print(f"Status paket: {paket.status}")

    def proses_antrean(self):
        paket = self.antrean.dequeue()
        if paket is None:
            print("Antrean kosong.")
            return
        if paket.status != "Diproses":
            print("Status paket tidak valid untuk pengiriman.")
            return
        paket.ubah_status("Dalam Pengiriman")
        print(f"Paket {paket.id_paket} berhasil diberangkatkan.")
        print(f"Status sekarang: {paket.status}")

    def lihat_riwayat_status(self):
        id_paket = input("Masukkan ID paket: ")

        paket = self.paket.cari(id_paket)

        if paket is None:
            print("Paket tidak ditemukan.")
            return

        print(f"\n=== RIWAYAT STATUS {paket.id_paket} ===")

        riwayat = paket.riwayat_status.tampilkan()

        for nomor, status in enumerate(riwayat, start=1):
            print(f"{nomor}. {status}")

        print(f"\nStatus saat ini: {paket.status}")
    
    def jalankan(self):
        while True:
            print("\n=== SISTEM MANAJEMEN EKSPEDISI ===")
            print("1. Tambah paket")
            print("2. Tampilkan semua paket")
            print("3. Cari paket")
            print("4. Ubah tujuan paket")
            print("5. Hapus paket")
            print("6. Masukkan paket ke antrean")
            print("7. Proses antrean berikutnya")
            print("8 Lihat Riwayat Status Paket")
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
            elif pilihan == "0":
                print("Program selesai.")
                break
            else:
                print("Pilihan menu tidak valid.")


if __name__ == "__main__":
    AplikasiEkspedisi().jalankan()
