from main import AplikasiEkspedisi
from models.lokasi import Lokasi
from models.paket import Paket


def buat_paket(id_paket):
    return Paket(
        id_paket,
        "Barang pengujian",
        1,
        "Medan"
    )


def buat_aplikasi():
    return AplikasiEkspedisi()


def test_hapus_paket_membersihkan_array_bst_queue_dan_undo():
    app = buat_aplikasi()

    paket_a = buat_paket("PKT101")
    paket_b = buat_paket("PKT102")

    app.paket.tambah(paket_a)
    app.paket.tambah(paket_b)

    # Kedua paket masuk ke antrean dan memiliki catatan Undo.
    assert app.masukkan_antrean("PKT101") is True
    assert app.masukkan_antrean("PKT102") is True

    # Hapus paket A melalui aplikasi utama.
    assert app.hapus_paket("PKT101") is True

    # Paket A harus hilang dari Array dan BST.
    assert app.paket.cari("PKT101") is None
    assert app.indeks_paket.search("PKT101") is None

    # Paket B tetap berada dalam antrean.
    assert app.antrean.tampilkan() == [paket_b]

    # Riwayat Undo paket B harus tetap tersedia.
    assert app.riwayat_undo.peek()[1] is paket_b

    # Undo paket B masih harus dapat dijalankan.
    assert app.undo_perubahan() is True
    assert paket_b.status == Paket.CREATED

    assert app.antrean.is_empty()
    assert app.riwayat_undo.is_empty()


def test_hapus_paket_membersihkan_semua_riwayat_undo_miliknya():
    app = buat_aplikasi()

    paket_a = buat_paket("PKT201")
    paket_b = buat_paket("PKT202")

    app.paket.tambah(paket_a)
    app.paket.tambah(paket_b)

    app.masukkan_antrean("PKT201")
    app.masukkan_antrean("PKT202")

    # Memproses paket A menghasilkan catatan Undo kedua.
    assert app.proses_antrean() is paket_a
    assert paket_a.status == Paket.SORTING

    # Hapus paket A.
    assert app.hapus_paket("PKT201") is True

    assert app.paket.cari("PKT201") is None
    assert app.indeks_paket.search("PKT201") is None

    # Paket B tetap menjadi catatan Undo teratas.
    assert app.riwayat_undo.peek()[1] is paket_b

    # Undo paket B tetap bekerja.
    assert app.undo_perubahan() is True
    assert paket_b.status == Paket.CREATED

    # Tidak boleh tersisa riwayat Undo milik paket A.
    assert app.riwayat_undo.is_empty()


def test_hapus_paket_tidak_ditemukan_tidak_mengubah_data():
    app = buat_aplikasi()

    paket = buat_paket("PKT301")
    app.paket.tambah(paket)

    app.masukkan_antrean("PKT301")

    undo_sebelum = app.riwayat_undo.peek()

    hasil = app.hapus_paket("PKT999")

    assert hasil is False

    # Data asli tidak boleh ikut berubah.
    assert app.paket.cari("PKT301") is paket
    assert app.indeks_paket.search("PKT301") is paket
    assert app.antrean.tampilkan() == [paket]
    assert app.riwayat_undo.peek() is undo_sebelum
    assert paket.status == Paket.WAITING
def test_hapus_paket_ditolak_jika_memiliki_pengiriman():
    app = buat_aplikasi()

    # Daftarkan lokasi asal dan tujuan.
    app.daftarkan_lokasi(
        Lokasi("L001", "Pekanbaru", "Jl. Sudirman")
    )
    app.daftarkan_lokasi(
        Lokasi("L002", "Medan", "Jl. Gatot Subroto")
    )

    app.hubungkan_lokasi("L001", "L002")

    paket = buat_paket("PKT401")
    app.paket.tambah(paket)

    # Buat data pengiriman yang merujuk pada paket.
    pengiriman = app.buat_pengiriman(
        "PG401",
        "PKT401",
        "L001"
    )

    # Masukkan paket ke antrean untuk menguji
    # bahwa kegagalan penghapusan tidak mengubahnya.
    assert app.masukkan_antrean("PKT401") is True

    undo_sebelum = app.riwayat_undo.peek()

    # Penghapusan harus ditolak.
    assert app.hapus_paket("PKT401") is False

    # Paket tetap terdaftar di Array dan BST.
    assert app.paket.cari("PKT401") is paket
    assert app.indeks_paket.search("PKT401") is paket

    # Data pengiriman tetap tersimpan.
    assert app.cari_pengiriman("PG401") is pengiriman
    assert pengiriman.paket is paket

    # Queue dan Undo tidak boleh berubah.
    assert app.antrean.tampilkan() == [paket]
    assert app.riwayat_undo.peek() is undo_sebelum
    assert paket.status == Paket.WAITING