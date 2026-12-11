
import pytest

from main import AplikasiEkspedisi
from models.paket import Paket
from structures.array_paket import ArrayPaket
from structures.linked_list import LinkedList
from structures.queue import Queue
from structures.stack import Stack


def buat_aplikasi_dengan_paket(*paket):
    aplikasi = AplikasiEkspedisi()
    for item in paket:
        aplikasi.paket.tambah(item)
    return aplikasi


def test_array_paket():
    data = ArrayPaket(1)
    p1 = Paket("PKT001", "Buku", 1, "Pekanbaru")
    p2 = Paket("PKT002", "Sepatu", 2, "Dumai")
    data.tambah(p1)
    data.tambah(p2)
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
    assert paket.riwayat_status.tampilkan() == [Paket.CREATED]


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
    paket.pulihkan_status(Paket.WAITING)
    assert paket.status == Paket.WAITING
    paket.pulihkan_status(Paket.CREATED)
    assert paket.status == Paket.CREATED
    with pytest.raises(ValueError):
        paket.pulihkan_status(Paket.SORTING)


@pytest.mark.parametrize(
    "berat",
    [0, -1, "bukan angka", None, float("nan"), float("inf")],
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
        ("PKT111", "Buku", ""),
    ],
)
def test_constructor_menolak_data_teks_kosong(id_paket, deskripsi, tujuan):
    with pytest.raises(ValueError):
        Paket(id_paket, deskripsi, 1, tujuan)


# Tahap 2: integrasi Queue dan pembatalan paket.

def test_masukkan_antrean_mengubah_status_dan_mencegah_duplikasi():
    paket = Paket("PKT201", "Buku", 1, "Pekanbaru")
    aplikasi = buat_aplikasi_dengan_paket(paket)

    assert aplikasi.masukkan_antrean("PKT201") is True
    assert paket.status == Paket.WAITING
    assert aplikasi.antrean.tampilkan() == [paket]
    assert aplikasi.masukkan_antrean("PKT201") is False
    assert aplikasi.antrean.tampilkan() == [paket]


def test_queue_memproses_paket_dengan_urutan_fifo():
    p1 = Paket("PKT202", "Buku", 1, "Pekanbaru")
    p2 = Paket("PKT203", "Sepatu", 2, "Dumai")
    aplikasi = buat_aplikasi_dengan_paket(p1, p2)

    aplikasi.masukkan_antrean(p1.id_paket)
    aplikasi.masukkan_antrean(p2.id_paket)

    assert aplikasi.proses_antrean() is p1
    assert p1.status == Paket.SORTING
    assert p2.status == Paket.WAITING
    assert aplikasi.antrean.tampilkan() == [p2]

    assert aplikasi.proses_antrean() is p2
    assert p2.status == Paket.SORTING
    assert aplikasi.antrean.is_empty()


def test_pembatalan_paket_waiting_mengeluarkan_dari_queue_tetapi_tetap_disimpan():
    paket = Paket("PKT204", "Buku", 1, "Pekanbaru")
    aplikasi = buat_aplikasi_dengan_paket(paket)
    aplikasi.masukkan_antrean(paket.id_paket)

    assert aplikasi.batalkan_paket(paket.id_paket) is True
    assert paket.status == Paket.CANCELLED
    assert aplikasi.antrean.is_empty()
    assert aplikasi.paket.cari(paket.id_paket) is paket
    assert Paket.CANCELLED in paket.riwayat_status.tampilkan()


def test_pembatalan_paket_created_tidak_menghapus_objek():
    paket = Paket("PKT205", "Buku", 1, "Pekanbaru")
    aplikasi = buat_aplikasi_dengan_paket(paket)

    assert aplikasi.batalkan_paket(paket.id_paket) is True
    assert paket.status == Paket.CANCELLED
    assert aplikasi.paket.cari(paket.id_paket) is paket


def test_pembatalan_paket_sorting_diperbolehkan():
    paket = Paket("PKT206", "Buku", 1, "Pekanbaru")
    aplikasi = buat_aplikasi_dengan_paket(paket)
    aplikasi.masukkan_antrean(paket.id_paket)
    aplikasi.proses_antrean()

    assert aplikasi.batalkan_paket(paket.id_paket) is True
    assert paket.status == Paket.CANCELLED
    assert aplikasi.antrean.is_empty()


def test_pembatalan_setelah_in_transit_ditolak():
    paket = Paket("PKT207", "Buku", 1, "Pekanbaru")
    aplikasi = buat_aplikasi_dengan_paket(paket)
    aplikasi.masukkan_antrean(paket.id_paket)
    aplikasi.proses_antrean()
    aplikasi.kirim_paket(paket.id_paket)

    assert aplikasi.batalkan_paket(paket.id_paket) is False
    assert paket.status == Paket.IN_TRANSIT


# Tahap 3: Undo berbasis Stack dan invalidasi riwayat per paket.

def test_undo_masuk_antrean_mengembalikan_created_dan_menghapus_dari_queue():
    paket = Paket("PKT301", "Buku", 1, "Pekanbaru")
    aplikasi = buat_aplikasi_dengan_paket(paket)
    aplikasi.masukkan_antrean(paket.id_paket)

    assert aplikasi.undo_perubahan() is True
    assert paket.status == Paket.CREATED
    assert aplikasi.antrean.is_empty()
    assert paket.riwayat_status.tampilkan() == [
        Paket.CREATED,
        Paket.WAITING,
        Paket.CREATED,
    ]


def test_undo_proses_antrean_mengembalikan_paket_ke_depan_queue():
    p1 = Paket("PKT302", "Buku", 1, "Pekanbaru")
    p2 = Paket("PKT303", "Sepatu", 2, "Dumai")
    aplikasi = buat_aplikasi_dengan_paket(p1, p2)
    aplikasi.masukkan_antrean(p1.id_paket)
    aplikasi.masukkan_antrean(p2.id_paket)
    aplikasi.proses_antrean()

    assert aplikasi.undo_perubahan() is True
    assert p1.status == Paket.WAITING
    assert aplikasi.antrean.tampilkan() == [p1, p2]


def test_undo_ubah_tujuan_mengembalikan_tujuan_tanpa_mengubah_status():
    paket = Paket("PKT304", "Buku", 1, "Pekanbaru")
    aplikasi = buat_aplikasi_dengan_paket(paket)
    aplikasi.ubah_tujuan_paket(paket.id_paket, "Dumai")

    assert aplikasi.undo_perubahan() is True
    assert paket.tujuan == "Pekanbaru"
    assert paket.status == Paket.CREATED


def test_masuk_in_transit_menghapus_undo_paket_ini_saja():
    p1 = Paket("PKT305", "Buku", 1, "Pekanbaru")
    p2 = Paket("PKT306", "Sepatu", 2, "Dumai")
    aplikasi = buat_aplikasi_dengan_paket(p1, p2)

    # Urutan Stack: masuk A, masuk B, proses A.
    aplikasi.masukkan_antrean(p1.id_paket)
    aplikasi.masukkan_antrean(p2.id_paket)
    aplikasi.proses_antrean()

    assert aplikasi.kirim_paket(p1.id_paket) is True
    assert p1.status == Paket.IN_TRANSIT

    # Catatan A dibuang, tetapi catatan masuk antrean B tetap menjadi top Stack.
    assert aplikasi.riwayat_undo.peek()[1] is p2
    assert aplikasi.undo_perubahan() is True
    assert p2.status == Paket.CREATED
    assert aplikasi.antrean.is_empty()

    # Undo B tidak boleh memengaruhi status A.
    assert p1.status == Paket.IN_TRANSIT


def test_pembatalan_menghapus_undo_paket_yang_dibatalkan_saja():
    p1 = Paket("PKT307", "Buku", 1, "Pekanbaru")
    p2 = Paket("PKT308", "Sepatu", 2, "Dumai")
    aplikasi = buat_aplikasi_dengan_paket(p1, p2)
    aplikasi.masukkan_antrean(p1.id_paket)
    aplikasi.masukkan_antrean(p2.id_paket)

    assert aplikasi.batalkan_paket(p1.id_paket) is True
    assert aplikasi.riwayat_undo.peek()[1] is p2
    assert aplikasi.undo_perubahan() is True
    assert p2.status == Paket.CREATED
    assert p1.status == Paket.CANCELLED


def test_hapus_administratif_membersihkan_queue_dan_undo():
    paket = Paket("PKT309", "Buku", 1, "Pekanbaru")
    aplikasi = buat_aplikasi_dengan_paket(paket)
    aplikasi.masukkan_antrean(paket.id_paket)

    assert aplikasi.hapus_paket(paket.id_paket) is True
    assert aplikasi.paket.cari(paket.id_paket) is None
    assert aplikasi.antrean.is_empty()
    assert aplikasi.riwayat_undo.is_empty()
