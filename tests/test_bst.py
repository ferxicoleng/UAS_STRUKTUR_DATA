
import pytest

from models.paket import Paket
from structures.binary_search_tree import BinarySearchTree


def buat_paket(id_paket):
    """Membuat objek Paket untuk kebutuhan pengujian."""
    return Paket(id_paket, "Barang uji", 1, "Pekanbaru")


def buat_bst(daftar_id):
    """Membuat BST dari daftar ID paket."""
    bst = BinarySearchTree()

    for id_paket in daftar_id:
        bst.insert(buat_paket(id_paket))

    return bst


def test_inorder_mengurutkan_id_paket():
    bst = buat_bst([
        "PKT050",
        "PKT030",
        "PKT070",
        "PKT020",
        "PKT040",
    ])

    hasil = [paket.id_paket for paket in bst.inorder()]

    assert hasil == [
        "PKT020",
        "PKT030",
        "PKT040",
        "PKT050",
        "PKT070",
    ]


def test_inorder_pada_bst_kosong():
    bst = BinarySearchTree()

    assert bst.inorder() == []


def test_search_paket_ditemukan():
    bst = buat_bst(["PKT050", "PKT030", "PKT070"])

    hasil = bst.search("pkt030")

    assert hasil is not None
    assert hasil.id_paket == "PKT030"


def test_search_paket_tidak_ditemukan():
    bst = buat_bst(["PKT050", "PKT030", "PKT070"])

    assert bst.search("PKT999") is None


def test_search_menolak_id_kosong():
    bst = BinarySearchTree()

    with pytest.raises(ValueError):
        bst.search("")


def test_insert_menolak_id_duplikat():
    bst = BinarySearchTree()

    bst.insert(buat_paket("PKT050"))

    with pytest.raises(ValueError):
        bst.insert(buat_paket("PKT050"))

    assert len(bst) == 1


def test_delete_node_tanpa_anak():
    bst = buat_bst(["PKT050", "PKT030", "PKT070"])

    assert bst.delete("PKT030") is True
    assert bst.search("PKT030") is None
    assert len(bst) == 2


def test_delete_node_dengan_satu_anak():
    bst = buat_bst(["PKT050", "PKT030", "PKT020"])

    assert bst.delete("PKT030") is True

    hasil = [paket.id_paket for paket in bst.inorder()]

    assert hasil == ["PKT020", "PKT050"]
    assert len(bst) == 2


def test_delete_node_dengan_dua_anak():
    bst = buat_bst([
        "PKT050",
        "PKT030",
        "PKT070",
        "PKT060",
        "PKT080",
        "PKT065",
    ])

    assert bst.delete("PKT050") is True

    hasil = [paket.id_paket for paket in bst.inorder()]

    assert hasil == [
        "PKT030",
        "PKT060",
        "PKT065",
        "PKT070",
        "PKT080",
    ]

    assert bst.root.key == "PKT060"
    assert len(bst) == 5


def test_delete_root_satu_satunya_node():
    bst = buat_bst(["PKT050"])

    assert bst.delete("PKT050") is True
    assert bst.root is None
    assert len(bst) == 0


def test_delete_paket_tidak_ditemukan():
    bst = buat_bst(["PKT050", "PKT030"])

    assert bst.delete("PKT999") is False
    assert len(bst) == 2
