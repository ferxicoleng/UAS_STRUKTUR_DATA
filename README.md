# Sistem Manajemen Distribusi dan Pengiriman Barang

**Proyek UAS Struktur Data — Kelompok 3**

Aplikasi ini merupakan sistem manajemen ekspedisi berbasis Python yang menerapkan konsep Object-Oriented Programming (OOP) dan berbagai struktur data untuk mengelola paket, pelanggan, antrean pengiriman, riwayat status, serta jaringan lokasi pengiriman.

## Fitur Aplikasi

### 1. Pengelolaan Paket
- Menambahkan data paket.
- Menampilkan seluruh paket.
- Mencari paket berdasarkan ID.
- Mengubah tujuan paket.
- Menghapus data paket secara administratif.
- Membatalkan pengiriman tanpa menghapus data paket.
- Melihat riwayat perubahan status paket.

### 2. Pengelolaan Status Pengiriman
- Mengatur transisi status paket berdasarkan aturan yang ditentukan.
- Mencegah perpindahan status yang tidak valid.
- Menyimpan riwayat status setiap paket.
- Mendukung fitur Undo untuk perubahan tertentu.
- Membatasi Undo per paket ketika paket memasuki tahap In Transit.
- Menjadikan pembatalan sebagai status terminal.

Urutan status paket:

`Created → Waiting for Pickup → Sorting → In Transit → Arrived at Drop Point → Out for Delivery → Completed`

Paket juga dapat dibatalkan sebelum memasuki tahap In Transit.

### 3. Pengelolaan Pelanggan
- Menambahkan data pelanggan.
- Mencari pelanggan berdasarkan ID.
- Menghapus data pelanggan.
- Mencegah ID pelanggan duplikat.

### 4. Pengelolaan Antrean
- Memasukkan paket ke antrean.
- Memproses paket berdasarkan prinsip FIFO (First In, First Out).
- Menampilkan antrean paket.
- Mendukung pengembalian paket ke posisi antrean melalui Undo.

### 5. Integrasi Lokasi dan Pengiriman
Melalui kelas `AplikasiEkspedisi`, sistem menyediakan:
- Pendaftaran lokasi.
- Penghubungan antarlokasi.
- Pendaftaran kurir.
- Pembuatan data pengiriman.
- Pencarian data pengiriman.
- Penentuan rute terpendek menggunakan BFS.

Fitur integrasi tersebut tersedia melalui metode aplikasi dan belum seluruhnya terhubung ke menu CLI.

## Struktur Data yang Digunakan

| Struktur Data | Implementasi | Fungsi |
|---|---|---|
| Array Dinamis | `ArrayPaket` | Menyimpan objek paket |
| Linked List | `LinkedList` | Menyimpan riwayat status dan menangani collision Hash Table |
| Stack | `Stack` | Menyimpan riwayat aksi untuk Undo |
| Queue | `Queue` | Mengelola antrean paket dengan FIFO |
| Binary Search Tree | `BinarySearchTree` | Mengindeks paket berdasarkan ID |
| Hash Table | `HashTable` | Menyimpan data pelanggan menggunakan Separate Chaining |
| Graph | `Graph` | Merepresentasikan jaringan lokasi pengiriman |

### Detail Implementasi
- **Array Dinamis:** mendukung pembesaran kapasitas otomatis.
- **Linked List:** menggunakan node yang saling terhubung.
- **Stack:** menggunakan prinsip LIFO (Last In, First Out).
- **Queue:** menggunakan prinsip FIFO (First In, First Out).
- **BST:** mendukung pencarian, penambahan, penghapusan, dan traversal inorder.
- **Hash Table:** menggunakan Separate Chaining, perhitungan load factor, dan resizing otomatis.
- **Graph:** menggunakan Adjacency List serta mendukung BFS, DFS, dan pencarian rute terpendek.

## Struktur Folder

```text
UAS_STRUKTUR_DATA/
│
├── .gitignore
├── README.md
├── main.py
│
├── models/
│   ├── __init__.py
│   ├── paket.py
│   ├── pelanggan.py
│   ├── kurir.py
│   ├── lokasi.py
│   └── pengiriman.py
│
├── structures/
│   ├── __init__.py
│   ├── array_paket.py
│   ├── linked_list.py
│   ├── stack.py
│   ├── queue.py
│   ├── binary_search_tree.py
│   ├── hash_table.py
│   └── graph.py
│
└── tests/
    ├── test_structures.py
    ├── test_array_paket_validasi.py
    ├── test_bst.py
    ├── test_graph.py
    ├── test_hash_table.py
    ├── test_integrasi_bst.py
    ├── test_integrasi_pelanggan.py
    ├── test_integrasi_pengiriman.py
    └── test_models_pengiriman.py
```

## Persyaratan

- Python 3.13 atau versi Python 3 yang kompatibel.
- pytest untuk menjalankan pengujian.

## Cara Menjalankan Aplikasi

Buka terminal pada direktori utama proyek.

Jalankan aplikasi menggunakan:

```powershell
py main.py
```

## Cara Menjalankan Pengujian

Jika pytest belum terpasang, instal terlebih dahulu:

```powershell
py -m pip install pytest
```

Jalankan seluruh pengujian:

```powershell
py -m pytest -v
```

Pengujian mencakup validasi, operasi struktur data, dan integrasi antarkomponen aplikasi.

## Pengelolaan File

Repository menggunakan `.gitignore` untuk mengecualikan file yang tidak perlu dilacak Git, seperti:

- `__pycache__/`
- `*.pyc`
- `.pytest_cache/`
- Folder virtual environment.
- File konfigurasi editor lokal.

## Catatan Pengembangan

Proyek dikembangkan secara bertahap dengan pengujian untuk memeriksa fungsi setiap struktur data dan integrasinya.

Pengujian terakhir yang dijalankan pada tahap pengembangan ini menghasilkan **162 passed**.

Data yang digunakan untuk demonstrasi sebaiknya berupa data simulasi, bukan data pribadi nyata.

---

**Kelompok 3 — UAS Struktur Data**