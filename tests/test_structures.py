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
