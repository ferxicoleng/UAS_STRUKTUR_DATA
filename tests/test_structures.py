import pytest
from models.paket import Paket
from structures.array_paket import ArrayPaket
from structures.queue import Queue
from structures.stack import Stack
from structures.linked_list import LinkedList


def test_array_paket():
    data = ArrayPaket(1)
    p1 = Paket("PKT001", "Buku", 1, "Pekanbaru")
    p2 = Paket("PKT002", "Sepatu", 2, "Dumai")
    data.tambah(p1)
    data.tambah(p2)  # memicu resize
    assert len(data) == 2
    assert data.cari("pkt002") is p2
    assert data.hapus("PKT001") is p1
    assert len(data) == 1


def test_queue_fifo():
    queue = Queue()
    queue.enqueue("A")
    queue.enqueue("B")
    assert queue.front() == "A"
    assert queue.dequeue() == "A"
    assert queue.dequeue() == "B"
    assert queue.is_empty()


def test_stack_lifo():
    stack = Stack()
    stack.push("sebelumnya")
    stack.push("terbaru")
    assert stack.pop() == "terbaru"


def test_linked_list():
    linked = LinkedList()
    linked.tambah_akhir("Dibuat")
    linked.tambah_akhir("Diproses")
    assert linked.tampilkan() == ["Dibuat", "Diproses"]
    assert linked.hapus("Dibuat")


def test_status_awal_paket():
    paket = Paket("PKT101", "Buku", 1, "Pekanbaru")

    assert paket.status == Paket.CREATED
    assert paket.riwayat_status.tampilkan() == [
        Paket.CREATED
    ]


def test_transisi_status_normal():
    paket = Paket("PKT102", "Sepatu", 2, "Dumai")

    paket.ubah_status(Paket.WAITING)
    paket.ubah_status(Paket.SORTING)
    paket.ubah_status(Paket.IN_TRANSIT)
    paket.ubah_status(Paket.ARRIVED)
    paket.ubah_status(Paket.OUT_FOR_DELIVERY)
    paket.ubah_status(Paket.COMPLETED)

    assert paket.status == Paket.COMPLETED


def test_transisi_status_tidak_boleh_melompat():
    paket = Paket("PKT103", "Laptop", 2, "Pekanbaru")

    with pytest.raises(ValueError):
        paket.ubah_status(Paket.COMPLETED)


def test_ubah_tujuan_tidak_mengubah_status():
    paket = Paket("PKT104", "Buku", 1, "Pekanbaru")

    paket.ubah_status(Paket.WAITING)
    paket.ubah_status(Paket.SORTING)

    paket.ubah_tujuan("Dumai")

    assert paket.tujuan == "Dumai"
    assert paket.status == Paket.SORTING


def test_ubah_tujuan_dilarang_setelah_in_transit():
    paket = Paket("PKT105", "Sepatu", 2, "Pekanbaru")

    paket.ubah_status(Paket.WAITING)
    paket.ubah_status(Paket.SORTING)
    paket.ubah_status(Paket.IN_TRANSIT)

    with pytest.raises(ValueError):
        paket.ubah_tujuan("Dumai")


def test_pembatalan_terminal():
    paket = Paket("PKT106", "Buku", 1, "Pekanbaru")

    paket.batalkan()

    assert paket.status == Paket.CANCELLED

    with pytest.raises(ValueError):
        paket.ubah_status(Paket.WAITING)

    with pytest.raises(ValueError):
        paket.ubah_tujuan("Dumai")



def test_undo_status_satu_langkah():
    paket = Paket("PKT107", "Buku", 1, "Pekanbaru")

    paket.ubah_status(Paket.WAITING)
    paket.ubah_status(Paket.SORTING)

    # Undo pertama: Sorting -> Waiting
    paket.pulihkan_status(Paket.WAITING)
    assert paket.status == Paket.WAITING

    # Undo kedua: Waiting -> Created
    paket.pulihkan_status(Paket.CREATED)
    assert paket.status == Paket.CREATED

    # Tidak boleh mengembalikan Created ke Sorting
    with pytest.raises(ValueError):
        paket.pulihkan_status(Paket.SORTING)

@pytest.mark.parametrize(
    "berat",
    [0, -1, "bukan angka", None, float("nan"), float("inf")]
)
def test_constructor_menolak_berat_tidak_valid(berat):
    with pytest.raises(ValueError):
        Paket("PKT108", "Buku", berat, "Pekanbaru")


def test_constructor_menerima_berat_berupa_string_angka():
    paket = Paket("PKT109", "Buku", "1.5", "Pekanbaru")

    assert paket.berat == 1.5
    assert isinstance(paket.berat, float)


@pytest.mark.parametrize(
    "id_paket, deskripsi, tujuan",
    [
        ("", "Buku", "Pekanbaru"),
        ("PKT110", "", "Pekanbaru"),
        ("PKT111", "Buku", "")
    ]
)
def test_constructor_menolak_data_teks_kosong(
    id_paket, deskripsi, tujuan
):
    with pytest.raises(ValueError):
        Paket(id_paket, deskripsi, 1, tujuan)

