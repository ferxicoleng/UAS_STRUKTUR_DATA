
import pytest

from models.paket import Paket
from structures.array_paket import ArrayPaket
from structures.binary_search_tree import BinarySearchTree


def buat_paket(id_paket="PKT001"):
    return Paket(
        id_paket,
        "Barang pengujian",
        1,
        "Pekanbaru"
    )


# ==========================================
# 1. PENGUJIAN VALIDASI KAPASITAS AWAL
# ==========================================

@pytest.mark.parametrize(
    "kapasitas",
    [
        0,
        -1,
        -10,
        2.5,
        "4",
        True,
        False,
        None
    ]
)
def test_kapasitas_awal_tidak_valid(kapasitas):
    with pytest.raises(ValueError):
        ArrayPaket(kapasitas_awal=kapasitas)


@pytest.mark.parametrize(
    "kapasitas",
    [1, 2, 4, 10, 100]
)
def test_kapasitas_awal_valid(kapasitas):
    array = ArrayPaket(kapasitas_awal=kapasitas)

    assert len(array) == 0
    assert len(array._data) == kapasitas


def test_kapasitas_default():
    array = ArrayPaket()

    assert len(array._data) == 4
    assert len(array) == 0


# ==========================================
# 2. PENGUJIAN PEMBESARAN KAPASITAS
# ==========================================

def test_perbesar_kapasitas():
    array = ArrayPaket(kapasitas_awal=1)

    array.tambah(buat_paket("PKT001"))

    assert len(array._data) == 1

    array.tambah(buat_paket("PKT002"))

    assert len(array._data) == 2
    assert len(array) == 2


def test_pembesaran_kapasitas_mempertahankan_data():
    array = ArrayPaket(kapasitas_awal=2)

    paket1 = buat_paket("PKT001")
    paket2 = buat_paket("PKT002")
    paket3 = buat_paket("PKT003")

    array.tambah(paket1)
    array.tambah(paket2)
    array.tambah(paket3)

    assert len(array._data) == 4
    assert len(array) == 3

    assert array.cari("PKT001") is paket1
    assert array.cari("PKT002") is paket2
    assert array.cari("PKT003") is paket3


def test_pembesaran_kapasitas_berulang():
    array = ArrayPaket(kapasitas_awal=1)

    for nomor in range(1, 9):
        array.tambah(
            buat_paket(f"PKT{nomor:03d}")
        )

    assert len(array) == 8
    assert len(array._data) == 8

    for nomor in range(1, 9):
        assert array.cari(f"PKT{nomor:03d}") is not None


# ==========================================
# 3. PENGUJIAN VALIDASI ID PADA CARI()
# ==========================================

@pytest.mark.parametrize(
    "id_paket",
    [
        "",
        "   ",
        None,
        123,
        12.5,
        True
    ]
)
def test_cari_menolak_id_tidak_valid(id_paket):
    array = ArrayPaket()

    with pytest.raises(ValueError):
        array.cari(id_paket)


def test_cari_id_valid_tanpa_bst():
    array = ArrayPaket()

    paket = buat_paket("PKT001")
    array.tambah(paket)

    assert array.cari("PKT001") is paket
    assert array.cari("pkt001") is paket


# ==========================================
# 4. PENGUJIAN VALIDASI ID PADA HAPUS()
# ==========================================

@pytest.mark.parametrize(
    "id_paket",
    [
        "",
        "   ",
        None,
        123,
        12.5,
        True
    ]
)
def test_hapus_menolak_id_tidak_valid(id_paket):
    array = ArrayPaket()

    with pytest.raises(ValueError):
        array.hapus(id_paket)


def test_hapus_id_valid_tanpa_bst():
    array = ArrayPaket()

    paket = buat_paket("PKT001")
    array.tambah(paket)

    hasil = array.hapus("PKT001")

    assert hasil is paket
    assert len(array) == 0
    assert array.cari("PKT001") is None


# ==========================================
# 5. PENGUJIAN VALIDASI KETIKA BST AKTIF
# ==========================================

@pytest.mark.parametrize(
    "id_paket",
    [
        "",
        "   ",
        None,
        123,
        True
    ]
)
def test_cari_menolak_id_tidak_valid_ketika_bst_aktif(
    id_paket
):
    bst = BinarySearchTree()
    array = ArrayPaket(indeks_paket=bst)

    with pytest.raises(ValueError):
        array.cari(id_paket)


@pytest.mark.parametrize(
    "id_paket",
    [
        "",
        "   ",
        None,
        123,
        True
    ]
)
def test_hapus_menolak_id_tidak_valid_ketika_bst_aktif(
    id_paket
):
    bst = BinarySearchTree()
    array = ArrayPaket(indeks_paket=bst)

    with pytest.raises(ValueError):
        array.hapus(id_paket)


def test_cari_dan_hapus_ketika_bst_aktif():
    bst = BinarySearchTree()
    array = ArrayPaket(indeks_paket=bst)

    paket = buat_paket("PKT001")
    array.tambah(paket)

    assert array.cari("PKT001") is paket
    assert bst.search("PKT001") is paket

    hasil = array.hapus("PKT001")

    assert hasil is paket
    assert len(array) == 0
    assert len(bst) == 0
    assert array.cari("PKT001") is None
    assert bst.search("PKT001") is None
