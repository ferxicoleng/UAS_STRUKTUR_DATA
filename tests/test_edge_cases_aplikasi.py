
from main import AplikasiEkspedisi
from models.paket import Paket


def buat_paket_uji(app, id_paket="PKT001"):
    paket = Paket(
        id_paket,
        "Barang pengujian",
        2.5,
        "Medan"
    )
    app.paket.tambah(paket)
    return paket


def test_paket_yang_sama_tidak_boleh_masuk_antrean_dua_kali():
    app = AplikasiEkspedisi()
    paket = buat_paket_uji(app)

    hasil_pertama = app.masukkan_antrean(paket.id_paket)
    hasil_kedua = app.masukkan_antrean(paket.id_paket)

    assert hasil_pertama is True
    assert hasil_kedua is False
    assert paket.status == Paket.WAITING


def test_paket_dibatalkan_saat_menunggu_tidak_bisa_diproses_atau_dikirim():
    app = AplikasiEkspedisi()
    paket = buat_paket_uji(app)

    assert app.masukkan_antrean(paket.id_paket) is True

    hasil_batal = app.batalkan_paket(paket.id_paket)

    assert hasil_batal is True
    assert paket.status == Paket.CANCELLED

    hasil_proses = app.proses_antrean()
    hasil_kirim = app.kirim_paket(paket.id_paket)

    assert hasil_proses is None
    assert hasil_kirim is False
    assert paket.status == Paket.CANCELLED


def test_undo_mengembalikan_status_paket_dengan_benar():
    app = AplikasiEkspedisi()
    paket = buat_paket_uji(app)

    # Masukkan paket ke antrean.
    assert app.masukkan_antrean(paket.id_paket) is True
    assert paket.status == Paket.WAITING

    # Undo harus mengembalikan status ke CREATED.
    assert app.undo_perubahan() is True
    assert paket.status == Paket.CREATED

    # Paket harus sudah keluar dari antrean.
    assert app.antrean.is_empty()
    assert app.antrean.tampilkan() == []

    # Riwayat Undo harus kosong.
    assert app.riwayat_undo.is_empty()


def test_undo_proses_antrean_mengembalikan_paket_ke_antrean():
    app = AplikasiEkspedisi()
    paket = buat_paket_uji(app)

    # Masukkan paket ke antrean.
    assert app.masukkan_antrean(paket.id_paket) is True

    # Proses paket sehingga berubah menjadi SORTING.
    hasil = app.proses_antrean()

    assert hasil is paket
    assert paket.status == Paket.SORTING
    assert app.antrean.is_empty()
    assert app.antrean.tampilkan() == []

    # Undo proses harus mengembalikan status dan antrean.
    assert app.undo_perubahan() is True

    assert paket.status == Paket.WAITING
    assert app.antrean.tampilkan() == [paket]
    assert app.antrean.front() is paket

def test_undo_bertingkat_mengembalikan_semua_perubahan():
    app = AplikasiEkspedisi()
    paket = buat_paket_uji(app)

    # Perubahan pertama: CREATED -> WAITING
    assert app.masukkan_antrean(paket.id_paket) is True
    assert paket.status == Paket.WAITING

    # Perubahan kedua: WAITING -> SORTING
    hasil = app.proses_antrean()

    assert hasil is paket
    assert paket.status == Paket.SORTING
    assert app.antrean.is_empty()

    # Undo pertama: SORTING -> WAITING
    assert app.undo_perubahan() is True

    assert paket.status == Paket.WAITING
    assert app.antrean.front() is paket

    # Undo kedua: WAITING -> CREATED
    assert app.undo_perubahan() is True

    assert paket.status == Paket.CREATED
    assert app.antrean.is_empty()

    # Tidak boleh ada riwayat Undo tersisa.
    assert app.riwayat_undo.is_empty()


def test_pembatalan_membersihkan_seluruh_riwayat_undo_paket():
    app = AplikasiEkspedisi()
    paket = buat_paket_uji(app)

    # Membuat riwayat Undo.
    assert app.masukkan_antrean(paket.id_paket) is True
    assert app.undo_perubahan() is True

    # Membuat riwayat Undo kembali.
    assert app.masukkan_antrean(paket.id_paket) is True

    assert not app.riwayat_undo.is_empty()

    # Batalkan paket.
    assert app.batalkan_paket(paket.id_paket) is True

    assert paket.status == Paket.CANCELLED
    assert app.riwayat_undo.is_empty()
    assert app.antrean.is_empty()

    # Undo tidak boleh menghidupkan kembali paket.
    assert app.undo_perubahan() is False
    assert paket.status == Paket.CANCELLED


def test_pengiriman_membersihkan_riwayat_undo_paket():
    app = AplikasiEkspedisi()
    paket = buat_paket_uji(app)

    # Siapkan riwayat Undo.
    assert app.masukkan_antrean(paket.id_paket) is True
    assert app.proses_antrean() is paket

    assert not app.riwayat_undo.is_empty()

    # Kirim paket.
    assert app.kirim_paket(paket.id_paket) is True

    assert paket.status == Paket.IN_TRANSIT
    assert app.riwayat_undo.is_empty()

    # Undo tidak boleh mengembalikan status sebelumnya.
    assert app.undo_perubahan() is False
    assert paket.status == Paket.IN_TRANSIT

def test_penghapusan_satu_paket_tidak_merusak_paket_lain():
    app = AplikasiEkspedisi()

    paket_a = buat_paket_uji(app, "PKT001")
    paket_b = buat_paket_uji(app, "PKT002")

    # Masukkan kedua paket ke antrean.
    assert app.masukkan_antrean("PKT001") is True
    assert app.masukkan_antrean("PKT002") is True

    # Pastikan keduanya tercatat.
    assert app.antrean.tampilkan() == [paket_a, paket_b]

    # Hapus paket pertama.
    assert app.hapus_paket("PKT001") is True

    # Paket A harus hilang dari Array dan BST.
    assert app.paket.cari("PKT001") is None
    assert app.indeks_paket.search("PKT001") is None

    # Paket A tidak boleh tertinggal di Queue.
    assert app.antrean.tampilkan() == [paket_b]

    # Paket B harus tetap tersedia.
    assert app.paket.cari("PKT002") is paket_b
    assert app.indeks_paket.search("PKT002") is paket_b

    # Undo untuk paket B harus tetap berfungsi.
    assert app.undo_perubahan() is True
    assert paket_b.status == Paket.CREATED

    # Paket A tidak boleh dapat ditemukan kembali.
    assert app.paket.cari("PKT001") is None


def test_penghapusan_paket_tidak_menghapus_riwayat_undo_paket_lain():
    app = AplikasiEkspedisi()

    paket_a = buat_paket_uji(app, "PKT001")
    paket_b = buat_paket_uji(app, "PKT002")

    assert app.masukkan_antrean("PKT001") is True
    assert app.masukkan_antrean("PKT002") is True

    # Hapus paket A.
    assert app.hapus_paket("PKT001") is True

    # Riwayat paket B harus tetap tersedia.
    assert not app.riwayat_undo.is_empty()

    # Undo harus bekerja untuk paket B.
    assert app.undo_perubahan() is True

    assert paket_b.status == Paket.CREATED
    assert paket_a.status == Paket.WAITING
    assert app.riwayat_undo.is_empty()

def test_konsistensi_semua_struktur_setelah_operasi_berurutan():
    app = AplikasiEkspedisi()

    paket_a = buat_paket_uji(app, "PKT001")
    paket_b = buat_paket_uji(app, "PKT002")
    paket_c = buat_paket_uji(app, "PKT003")

    # Paket A: masuk antrean lalu diproses.
    assert app.masukkan_antrean("PKT001") is True

    # Paket B: masuk antrean lalu dibatalkan.
    assert app.masukkan_antrean("PKT002") is True
    assert app.batalkan_paket("PKT002") is True

    # Paket C: masuk antrean lalu di-Undo.
    assert app.masukkan_antrean("PKT003") is True
    assert app.undo_perubahan() is True

    # Proses paket A.
    hasil = app.proses_antrean()
    assert hasil is paket_a

    # Periksa status seluruh paket.
    assert paket_a.status == Paket.SORTING
    assert paket_b.status == Paket.CANCELLED
    assert paket_c.status == Paket.CREATED

    # Periksa Array.
    assert len(app.paket) == 3

    # Periksa BST.
    assert app.indeks_paket.search("PKT001") is paket_a
    assert app.indeks_paket.search("PKT002") is paket_b
    assert app.indeks_paket.search("PKT003") is paket_c

    # Periksa Queue.
    assert app.antrean.is_empty()

    # Periksa Stack.
    # Riwayat Undo paket A masih ada karena belum dikirim.
    assert not app.riwayat_undo.is_empty()
    assert app.riwayat_undo.peek()[1] is paket_a
