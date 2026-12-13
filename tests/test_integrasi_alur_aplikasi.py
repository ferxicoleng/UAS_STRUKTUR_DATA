
from main import AplikasiEkspedisi
from models.paket import Paket


def buat_paket(id_paket, tujuan="Medan"):
    return Paket(
        id_paket,
        "Barang pengujian",
        1,
        tujuan
    )


def test_alur_paket_dari_created_sampai_in_transit():
    app = AplikasiEkspedisi()

    paket_a = buat_paket("PKT501")
    paket_b = buat_paket("PKT502")

    # 1. Tambahkan paket.
    app.paket.tambah(paket_a)
    app.paket.tambah(paket_b)

    assert app.paket.cari("PKT501") is paket_a
    assert app.paket.cari("PKT502") is paket_b
    assert app.indeks_paket.search("PKT501") is paket_a
    assert app.indeks_paket.search("PKT502") is paket_b

    # 2. Masukkan paket ke antrean.
    assert app.masukkan_antrean("PKT501") is True
    assert app.masukkan_antrean("PKT502") is True

    assert paket_a.status == Paket.WAITING
    assert paket_b.status == Paket.WAITING
    assert app.antrean.tampilkan() == [paket_a, paket_b]

    # 3. Proses antrean sesuai FIFO.
    assert app.proses_antrean() is paket_a
    assert app.proses_antrean() is paket_b

    assert paket_a.status == Paket.SORTING
    assert paket_b.status == Paket.SORTING
    assert app.antrean.is_empty()

    # 4. Kirim kedua paket.
    assert app.kirim_paket("PKT501") is True
    assert app.kirim_paket("PKT502") is True

    assert paket_a.status == Paket.IN_TRANSIT
    assert paket_b.status == Paket.IN_TRANSIT

    # 5. Undo kedua paket harus sudah dikunci.
    assert app.riwayat_undo.is_empty()

    # 6. Periksa riwayat status.
    assert paket_a.riwayat_status.tampilkan() == [
        Paket.CREATED,
        Paket.WAITING,
        Paket.SORTING,
        Paket.IN_TRANSIT
    ]

    assert paket_b.riwayat_status.tampilkan() == [
        Paket.CREATED,
        Paket.WAITING,
        Paket.SORTING,
        Paket.IN_TRANSIT
    ]

    # 7. Pastikan Array dan BST tetap konsisten.
    assert app.paket.cari("PKT501") is paket_a
    assert app.paket.cari("PKT502") is paket_b

    assert app.indeks_paket.search("PKT501") is paket_a
    assert app.indeks_paket.search("PKT502") is paket_b

    assert len(app.paket) == 2


def test_paket_created_tidak_bisa_langsung_dikirim():
    app = AplikasiEkspedisi()

    paket = buat_paket("PKT503")
    app.paket.tambah(paket)

    # Paket masih Created sehingga belum boleh dikirim.
    assert app.kirim_paket("PKT503") is False

    assert paket.status == Paket.CREATED
    assert app.riwayat_undo.is_empty()
    assert app.paket.cari("PKT503") is paket
    assert app.indeks_paket.search("PKT503") is paket
