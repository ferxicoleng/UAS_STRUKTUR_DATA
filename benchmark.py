
import random
import statistics
import time

from structures.array_paket import ArrayPaket
from structures.binary_search_tree import BinarySearchTree
from structures.queue import Queue
from structures.stack import Stack
from structures.hash_table import HashTable
from structures.graph import Graph


UKURAN_DATA = [100, 1000, 10000]
JUMLAH_PENGULANGAN = 5


class PaketUji:
    def __init__(self, id_paket):
        self.id_paket = id_paket


def buat_id(n):
    return [f"PKT{i:05d}" for i in range(n)]


def buat_urutan_acak(n):
    data = buat_id(n)
    random.Random(42).shuffle(data)
    return data


def buat_paket(data_id):
    return [PaketUji(id_paket) for id_paket in data_id]


def ukur_batch(persiapan, operasi):
    """
    Persiapan dilakukan sebelum timer dimulai.
    Timer hanya mengukur fungsi operasi.
    Hasil berupa median milidetik.
    """
    hasil = []

    for _ in range(JUMLAH_PENGULANGAN):
        objek = persiapan()

        mulai = time.perf_counter()
        operasi(objek)
        selesai = time.perf_counter()

        hasil.append((selesai - mulai) * 1000)

    return statistics.median(hasil)


def ukur_pembuatan(fungsi):
    """Mengukur waktu pembangunan struktur dari kondisi kosong."""
    hasil = []

    for _ in range(JUMLAH_PENGULANGAN):
        mulai = time.perf_counter()
        fungsi()
        selesai = time.perf_counter()

        hasil.append((selesai - mulai) * 1000)

    return statistics.median(hasil)


# ==========================================================
# ARRAY PAKET
# ==========================================================

def benchmark_array(n):
    data_id = buat_urutan_acak(n)
    data_paket = buat_paket(data_id)

    def persiapan_kosong():
        return ArrayPaket(), data_paket

    def tambah(data):
        array, paket = data
        for item in paket:
            array.tambah(item)

    def persiapan_terisi():
        array = ArrayPaket()
        for item in data_paket:
            array.tambah(item)
        return array

    def cari(array):
        for id_paket in data_id:
            array.cari(id_paket)

    def hapus(array):
        for id_paket in data_id:
            array.hapus(id_paket)

    return (
        ukur_batch(persiapan_kosong, tambah),
        ukur_batch(persiapan_terisi, cari),
        ukur_batch(persiapan_terisi, hapus),
    )


# ==========================================================
# BINARY SEARCH TREE
# ==========================================================

def benchmark_bst(n):
    data_id = buat_urutan_acak(n)
    data_paket = buat_paket(data_id)

    def persiapan_kosong():
        return BinarySearchTree(), data_paket

    def insert(data):
        bst, paket = data
        for item in paket:
            bst.insert(item)

    def persiapan_terisi():
        bst = BinarySearchTree()
        for item in data_paket:
            bst.insert(item)
        return bst

    def search(bst):
        for id_paket in data_id:
            bst.search(id_paket)

    def delete(bst):
        for id_paket in data_id:
            bst.delete(id_paket)

    return (
        ukur_batch(persiapan_kosong, insert),
        ukur_batch(persiapan_terisi, search),
        ukur_batch(persiapan_terisi, delete),
    )


# ==========================================================
# QUEUE
# ==========================================================

def benchmark_queue(n):
    data = list(range(n))

    def persiapan_kosong():
        return Queue()

    def enqueue(queue):
        for item in data:
            queue.enqueue(item)

    def persiapan_terisi():
        queue = Queue()
        for item in data:
            queue.enqueue(item)
        return queue

    def dequeue(queue):
        for _ in range(n):
            queue.dequeue()

    return (
        ukur_batch(persiapan_kosong, enqueue),
        ukur_batch(persiapan_terisi, dequeue),
    )


# ==========================================================
# STACK
# ==========================================================

def benchmark_stack(n):
    data = list(range(n))

    def persiapan_kosong():
        return Stack()

    def push(stack):
        for item in data:
            stack.push(item)

    def persiapan_terisi():
        stack = Stack()
        for item in data:
            stack.push(item)
        return stack

    def pop(stack):
        for _ in range(n):
            stack.pop()

    return (
        ukur_batch(persiapan_kosong, push),
        ukur_batch(persiapan_terisi, pop),
    )


# ==========================================================
# HASH TABLE
# ==========================================================

def benchmark_hash_table(n):
    data_id = buat_urutan_acak(n)

    def persiapan_kosong():
        return HashTable()

    def tambah(tabel):
        for key in data_id:
            tabel.tambah(key, key)

    def persiapan_terisi():
        tabel = HashTable()
        for key in data_id:
            tabel.tambah(key, key)
        return tabel

    def cari(tabel):
        for key in data_id:
            tabel.cari(key)

    def hapus(tabel):
        for key in data_id:
            tabel.hapus(key)

    return (
        ukur_batch(persiapan_kosong, tambah),
        ukur_batch(persiapan_terisi, cari),
        ukur_batch(persiapan_terisi, hapus),
    )


# ==========================================================
# GRAPH
# ==========================================================

def buat_graph_bintang(n):
    graph = Graph()

    for i in range(n):
        graph.tambah_lokasi(f"LOKASI{i:05d}")

    for i in range(1, n):
        graph.tambah_jalur(
            "LOKASI00000",
            f"LOKASI{i:05d}"
        )

    return graph


def benchmark_graph(n):

    def bfs(graph):
        graph.bfs("LOKASI00000")

    def dfs(graph):
        graph.dfs("LOKASI00000")

    return (
        ukur_pembuatan(lambda: buat_graph_bintang(n)),
        ukur_batch(lambda: buat_graph_bintang(n), bfs),
        ukur_batch(lambda: buat_graph_bintang(n), dfs),
    )


# ==========================================================
# MENAMPILKAN HASIL
# ==========================================================

def tampilkan_hasil(judul, ukuran, nama_operasi, hasil):
    print(f"\n{judul}")
    print("-" * 75)

    print(f"{'Jumlah Data':<15}", end="")

    for nama in nama_operasi:
        print(f"{nama:>20}", end="")

    print()

    for n in ukuran:
        print(f"{n:<15}", end="")

        for waktu in hasil[n]:
            print(f"{waktu:>17.4f} ms", end="")

        print()


def main():
    print("=" * 75)
    print("BENCHMARK STRUKTUR DATA - PROYEK EKSPEDISI")
    print(f"Pengulangan: {JUMLAH_PENGULANGAN} kali")
    print("=" * 75)

    hasil_array = {}
    hasil_bst = {}
    hasil_queue = {}
    hasil_stack = {}
    hasil_hash = {}
    hasil_graph = {}

    for n in UKURAN_DATA:
        print(f"\nMengukur dataset {n:,} data...")

        hasil_array[n] = benchmark_array(n)
        hasil_bst[n] = benchmark_bst(n)
        hasil_queue[n] = benchmark_queue(n)
        hasil_stack[n] = benchmark_stack(n)
        hasil_hash[n] = benchmark_hash_table(n)
        hasil_graph[n] = benchmark_graph(n)

    tampilkan_hasil(
        "ARRAY PAKET",
        UKURAN_DATA,
        ["Tambah", "Cari", "Hapus"],
        hasil_array
    )

    tampilkan_hasil(
        "BINARY SEARCH TREE",
        UKURAN_DATA,
        ["Insert", "Search", "Delete"],
        hasil_bst
    )

    tampilkan_hasil(
        "QUEUE",
        UKURAN_DATA,
        ["Enqueue", "Dequeue"],
        hasil_queue
    )

    tampilkan_hasil(
        "STACK",
        UKURAN_DATA,
        ["Push", "Pop"],
        hasil_stack
    )

    tampilkan_hasil(
        "HASH TABLE",
        UKURAN_DATA,
        ["Tambah", "Cari", "Hapus"],
        hasil_hash
    )

    tampilkan_hasil(
        "GRAPH",
        UKURAN_DATA,
        ["Pembuatan", "BFS", "DFS"],
        hasil_graph
    )

    print("\nKeterangan:")
    print("- Semua hasil adalah waktu batch dalam milidetik.")
    print("- Array, BST, dan Hash Table: operasi dilakukan terhadap seluruh data.")
    print("- Queue dan Stack: seluruh elemen dimasukkan atau dikeluarkan.")
    print("- Graph: menggunakan graph berbentuk bintang.")
    print("- Setup pencarian dan penghapusan tidak masuk waktu pengukuran.")
    print(
    f"- Hasil merupakan median dari "
    f"{JUMLAH_PENGULANGAN} kali pengulangan."
    )


if __name__ == "__main__":
    main()
