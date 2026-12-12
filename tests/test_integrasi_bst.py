
import pytest

from main import AplikasiEkspedisi
from models.paket import Paket
from structures.array_paket import ArrayPaket
from structures.binary_search_tree import BinarySearchTree


def buat_paket(id_paket):
    return Paket(
        id_paket,
        "Barang pengujian",
        1,
        "Pekanbaru"
    )


def buat_aplikasi():
    return AplikasiEkspedisi()


def test_tambah_paket_masuk_ke_array_dan_bst():
    app = buat_aplikasi()
    paket = buat_paket("PKT001")

    app.paket.tambah(paket)

    assert len(app.paket) == 1
    assert len(app.indeks_paket) == 1
    assert app.paket.cari("PKT001") is paket
    assert app.indeks_paket.search("PKT001") is paket


def test_pencarian_bst_mengembalikan_objek_yang_sama():
    app = buat_aplikasi()

    paket = buat_paket("PKT002")
    app.paket.tambah(paket)

    hasil = app.paket.cari("pkt002")

    assert hasil is paket


def test_hapus_paket_menghapus_dari_kedua_struktur():
    app = buat_aplikasi()
    paket = buat_paket("PKT003")

    app.paket.tambah(paket)

    hasil = app.paket.hapus("PKT003")

    assert hasil is paket
    assert len(app.paket) == 0
    assert len(app.indeks_paket) == 0
    assert app.paket.cari("PKT003") is None
    assert app.indeks_paket.search("PKT003") is None


def test_id_duplikat_ditolak():
    app = buat_aplikasi()

    app.paket.tambah(buat_paket("PKT004"))

    with pytest.raises(ValueError):
        app.paket.tambah(buat_paket("pkt004"))

    assert len(app.paket) == 1
    assert len(app.indeks_paket) == 1


def test_hapus_paket_tidak_ditemukan():
    app = buat_aplikasi()

    hasil = app.paket.hapus("PKT999")

    assert hasil is None
    assert len(app.paket) == 0
    assert len(app.indeks_paket) == 0


def test_id_paket_tidak_dapat_diubah():
    paket = buat_paket("PKT005")

    with pytest.raises(AttributeError):
        paket.id_paket = "PKT999"

    assert paket.id_paket == "PKT005"


def test_inorder_bst_sesuai_dengan_data_array():
    app = buat_aplikasi()

    daftar_id = [
        "PKT050",
        "PKT030",
        "PKT070",
        "PKT020",
        "PKT040"
    ]

    for id_paket in daftar_id:
        app.paket.tambah(buat_paket(id_paket))

    hasil_bst = [
        paket.id_paket
        for paket in app.indeks_paket.inorder()
    ]

    hasil_array = sorted(
        paket.id_paket
        for paket in app.paket.tampilkan_semua()
    )

    assert hasil_bst == hasil_array


def test_array_paket_tanpa_bst_tetap_berfungsi():
    array = ArrayPaket()
    paket = buat_paket("PKT006")

    array.tambah(paket)

    assert array.cari("PKT006") is paket
    assert array.hapus("PKT006") is paket
    assert len(array) == 0


def test_banyak_operasi_tambah_dan_hapus():
    app = buat_aplikasi()

    for nomor in range(1, 101):
        app.paket.tambah(
            buat_paket(f"PKT{nomor:03d}")
        )

    assert len(app.paket) == 100
    assert len(app.indeks_paket) == 100

    for nomor in range(1, 51):
        app.paket.hapus(f"PKT{nomor:03d}")

    assert len(app.paket) == 50
    assert len(app.indeks_paket) == 50

    for nomor in range(51, 101):
        id_paket = f"PKT{nomor:03d}"

        assert app.paket.cari(id_paket) is not None
        assert app.indeks_paket.search(id_paket) is not None

    for nomor in range(1, 51):
        id_paket = f"PKT{nomor:03d}"

        assert app.paket.cari(id_paket) is None
        assert app.indeks_paket.search(id_paket) is None
