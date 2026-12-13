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


@pytest.mark.parametrize(
    "kapasitas",
    [0, -1, 2.5, "4", True, None]
)
def test_kapasitas_awal_tidak_valid(kapasitas):
    with pytest.raises(ValueError):
        ArrayPaket(kapasitas_awal=kapasitas)


def test_kapasitas_awal_valid():
    array = ArrayPaket(kapasitas_awal=5)

    assert len(array) == 0
    assert len(array._data) == 5


def test_perbesar_kapasitas():
    array = ArrayPaket(kapasitas_awal=1)

    array.tambah(buat_paket("PKT001"))
    array.tambah(buat_paket("PKT002"))

    assert len(array) == 2
    assert len(array._data) == 2


@pytest.mark.parametrize(
    "id_paket",
    ["", "   ", None, 123]
)
def test_cari_menolak_id_tidak_valid(id_paket):
    array = ArrayPaket()

    with pytest.raises(ValueError):
        array.cari(id_paket)


@pytest.mark.parametrize(
    "id_paket",
    ["", "   ", None, 123]
)
def test_hapus_menolak_id_tidak_valid(id_paket):
    array = ArrayPaket()

    with pytest.raises(ValueError):
        array.hapus(id_paket)


def test_validasi_id_ketika_bst_aktif():
    bst = BinarySearchTree()
    array = ArrayPaket(indeks_paket=bst)

    with pytest.raises(ValueError):
        array.cari(None)

    with pytest.raises(ValueError):
        array.hapus(123)