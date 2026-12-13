# Sistem Manajemen Distribusi dan Pengiriman Barang

**Proyek UAS Struktur Data — Kelompok 3**

Aplikasi ini merupakan sistem manajemen ekspedisi berbasis Python yang menerapkan konsep Object-Oriented Programming (OOP) dan berbagai struktur data untuk mengelola paket, pelanggan, antrean pengiriman, riwayat status, serta jaringan lokasi pengiriman.

Repository: [UAS_STRUKTUR_DATA](https://github.com/ferxicoleng/UAS_STRUKTUR_DATA)

## 1. Fitur Aplikasi

### 1.1 Pengelolaan Paket

- Menambahkan data paket.
- Menampilkan seluruh paket.
- Mencari paket berdasarkan ID.
- Mengubah tujuan paket sebelum memasuki tahap In Transit.
- Menghapus data paket secara administratif.
- Mencegah penghapusan paket yang sudah memiliki data pengiriman.
- Membatalkan paket tanpa menghapus data paket.
- Melihat riwayat perubahan status paket.

ID paket bersifat tetap (immutable) untuk menjaga konsistensi indeks Binary Search Tree.

### 1.2 Pengelolaan Status Pengiriman

Sistem menerapkan aturan transisi status untuk mencegah perubahan status yang tidak valid.

Urutan status pengiriman:

`Created → Waiting for Pickup → Sorting → In Transit → Arrived at Drop Point → Out for Delivery → Completed`

Paket juga dapat dibatalkan melalui status `Cancelled` sebelum memasuki tahap In Transit.

Ketentuan tambahan:

- Pembatalan merupakan status terminal.
- Undo dibatasi per paket.
- Riwayat Undo paket dibersihkan ketika paket dibatalkan atau memasuki tahap In Transit.
- Riwayat perubahan status disimpan menggunakan Linked List.

Model Paket mendukung seluruh tahapan status tersebut. Namun, menu CLI aplikasi saat ini menyediakan alur operasional sampai tahap In Transit.

### 1.3 Pengelolaan Pelanggan

- Menambahkan pelanggan.
- Mencari pelanggan berdasarkan ID.
- Menghapus data pelanggan.
- Menolak ID pelanggan duplikat.
- Menggunakan Hash Table dengan metode Separate Chaining untuk penyimpanan data.

### 1.4 Pengelolaan Antrean

- Memasukkan paket ke antrean.
- Memproses paket berdasarkan prinsip FIFO (*First In, First Out*).
- Menampilkan antrean paket.
- Mengembalikan paket ke posisi depan antrean melalui Undo proses antrean.

### 1.5 Pengelolaan Riwayat dan Undo

- Menyimpan aksi yang dapat dibatalkan menggunakan Stack.
- Menjalankan Undo berdasarkan prinsip LIFO (*Last In, First Out*).
- Memulihkan perubahan status dan tujuan paket sesuai aturan yang berlaku.
- Mempertahankan riwayat Undo milik paket lain ketika satu paket dihapus atau dibatalkan.

### 1.6 Integrasi Lokasi, Kurir, dan Pengiriman

Melalui metode pada kelas `AplikasiEkspedisi`, sistem menyediakan:

- Pendaftaran lokasi.
- Penghubungan antarlokasi.
- Pendaftaran kurir.
- Pembuatan data pengiriman.
- Pencarian data pengiriman.
- Penampilan data pengiriman.
- Penentuan rute terpendek menggunakan BFS.

Fitur lokasi, kurir, dan pengiriman tersedia melalui metode aplikasi, tetapi belum seluruhnya terhubung dengan menu CLI.

Graph yang digunakan merupakan graph tidak berarah dan tidak berbobot. Oleh karena itu, rute terpendek dihitung berdasarkan jumlah sisi atau perpindahan antarlokasi, bukan jarak geografis maupun waktu perjalanan.

Pembuatan objek pengiriman juga tidak secara otomatis mengubah status paket. Pengelolaan status tetap menjadi tanggung jawab model `Paket` dan metode aplikasi yang terkait.

## 2. Struktur Data yang Digunakan

| Struktur Data | Implementasi | Fungsi |
|---|---|---|
| Array Dinamis | `ArrayPaket` | Penyimpanan utama objek paket |
| Linked List | `LinkedList` | Riwayat status paket dan penanganan collision Hash Table |
| Queue | `Queue` | Mengelola antrean paket dengan FIFO |
| Stack | `Stack` | Menyimpan riwayat aksi untuk Undo |
| Binary Search Tree | `BinarySearchTree` | Indeks sekunder pencarian paket berdasarkan ID |
| Hash Table | `HashTable` | Penyimpanan dan pencarian data pelanggan |
| Graph | `Graph` | Merepresentasikan jaringan lokasi pengiriman |

### 2.1 Detail Implementasi

**Array Dinamis (`ArrayPaket`)**

- Menggunakan array berbasis Python List dengan pengelolaan kapasitas sendiri.
- Kapasitas bertambah otomatis ketika penuh.
- Menyimpan objek `Paket` sebagai penyimpanan utama.
- Terintegrasi dengan BST sebagai indeks sekunder pencarian berdasarkan ID.

**Linked List (`LinkedList`)**

- Menggunakan node yang saling terhubung.
- Menyimpan riwayat perubahan status setiap paket.
- Digunakan sebagai bucket untuk menangani collision pada Hash Table.

**Queue**

- Menggunakan struktur node dengan penunjuk `front_node` dan `rear_node`.
- Menerapkan prinsip FIFO.
- Mendukung operasi enqueue, dequeue, dan pengembalian elemen ke depan antrean.

**Stack**

- Menggunakan struktur node dengan penunjuk `top`.
- Menerapkan prinsip LIFO.
- Menyimpan catatan aksi dan informasi yang diperlukan untuk menjalankan Undo.

**Binary Search Tree**

- Menyimpan ID paket sebagai key dan referensi objek Paket sebagai value.
- Mendukung insert, search, delete, dan inorder traversal.
- ID paket dibuat immutable untuk menjaga konsistensi key.
- Menggunakan BST biasa yang belum menerapkan mekanisme self-balancing.

**Hash Table**

- Menggunakan metode Separate Chaining dengan Linked List.
- Menggunakan polynomial hashing untuk menghitung indeks bucket.
- Mengelola load factor dan melakukan resize otomatis ketika batas load factor terlampaui.
- Batas load factor default adalah 0,75.

**Graph**

- Menggunakan Adjacency List untuk menyimpan hubungan antarlokasi.
- Menggunakan Set internal (`_adjacency_set`) untuk mempercepat pemeriksaan jalur duplikat.
- Mendukung penambahan dan penghapusan lokasi serta jalur.
- Mendukung Breadth-First Search (BFS), Depth-First Search (DFS), dan pencarian rute terpendek.
- BFS menggunakan `deque` untuk pengambilan elemen antrean yang efisien.

## 3. Hubungan Antarstruktur Data

Struktur data dalam aplikasi saling berhubungan sesuai tanggung jawabnya.

1. `ArrayPaket` menyimpan objek paket, sedangkan `BinarySearchTree` menjadi indeks sekunder berdasarkan ID paket.
2. `Paket` memiliki `LinkedList` untuk menyimpan riwayat status.
3. `Queue` mengatur urutan pemrosesan paket.
4. `Stack` menyimpan catatan perubahan yang dapat dibatalkan.
5. `HashTable` menyimpan objek pelanggan berdasarkan ID pelanggan.
6. `Graph` mengelola jaringan lokasi dan membantu menentukan rute pengiriman.
7. Objek `Pengiriman` menyimpan referensi ke objek Paket, Lokasi asal, Lokasi tujuan, Kurir (opsional), dan daftar rute.

## 4. Struktur Folder Proyek

```text
UAS_STRUKTUR_DATA/
│
├── .gitignore
├── README.md
├── main.py
├── benchmark.py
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
    ├── test_models_pengiriman.py
    ├── test_integrasi_hapus_paket.py
    ├── test_integrasi_alur_aplikasi.py
    └── test_edge_cases_aplikasi.py
```

## 5. Persyaratan Sistem

- Python 3.13 atau versi Python 3 yang kompatibel.
- pytest untuk menjalankan pengujian.
- Terminal yang dapat menjalankan perintah Python.

Lingkungan pengujian pengembangan menggunakan Python 3.13.7 dan pytest 9.2.0.

## 6. Cara Menjalankan Aplikasi

Buka terminal pada direktori utama proyek.

Jalankan aplikasi menggunakan:

```powershell
py main.py
```

Aplikasi akan menampilkan menu utama untuk pengelolaan paket, antrean, status pengiriman, Undo, dan pelanggan.

## 7. Cara Menjalankan Pengujian

Jika pytest belum terpasang, jalankan:

```powershell
py -m pip install pytest
```

Untuk menjalankan seluruh pengujian:

```powershell
py -m pytest -v
```

Pengujian mencakup:

- Operasi dan validasi setiap struktur data.
- Pengujian model Paket dan Pengiriman.
- Integrasi Array dengan BST.
- Integrasi pengelolaan pelanggan.
- Integrasi Graph, Lokasi, Kurir, dan Pengiriman.
- Pengujian alur aplikasi dari Created sampai In Transit.
- Pengujian penghapusan paket dan konsistensi antarstruktur.
- Pengujian edge case dan kondisi tidak valid.

**Hasil pengujian terakhir yang dilaporkan selama pengembangan: 178 passed.**

## 8. Benchmark dan Pengujian Performa

Proyek menyediakan `benchmark.py` untuk mengukur performa enam kelompok struktur data:

- Array Dinamis.
- Binary Search Tree.
- Queue.
- Stack.
- Hash Table.
- Graph.

Benchmark menggunakan ukuran dataset:

- 100 data.
- 1.000 data.
- 10.000 data.

Setiap pengukuran diulang sebanyak lima kali dan hasil yang ditampilkan merupakan median waktu eksekusi dalam milidetik.

Benchmark mengukur operasi batch, yaitu operasi yang dilakukan terhadap seluruh elemen dataset. Persiapan struktur data dipisahkan dari pengukuran pencarian dan penghapusan.

Untuk Graph, pengujian menggunakan graph berbentuk bintang agar proses pembangunan serta traversal dapat diamati pada jumlah simpul yang berbeda.

Jalankan benchmark menggunakan:

```powershell
py benchmark.py
```

Hasil benchmark digunakan sebagai bahan analisis empiris untuk dibandingkan dengan kompleksitas algoritma secara teoretis.

Waktu eksekusi dapat berbeda bergantung pada spesifikasi perangkat dan kondisi sistem saat pengujian.

## 9. Pengelolaan File dan Git

Repository menggunakan `.gitignore` untuk mengecualikan file yang tidak perlu dilacak Git, antara lain:

- `__pycache__/`
- `*.pyc`
- `.pytest_cache/`
- Folder virtual environment.
- File konfigurasi editor lokal.

## 10. Batasan Implementasi

Beberapa batasan implementasi proyek saat ini:

1. Fitur pendaftaran lokasi, penghubungan lokasi, pendaftaran kurir, dan pengelolaan pengiriman belum seluruhnya tersedia melalui menu CLI.
2. Pengelolaan status melalui menu aplikasi saat ini berjalan sampai tahap In Transit. Tahap selanjutnya tersedia pada model Paket.
3. Graph tidak menggunakan bobot jarak atau waktu. Rute terpendek ditentukan berdasarkan jumlah sisi.
4. Binary Search Tree belum menggunakan algoritma self-balancing.
5. Data aplikasi disimpan selama program berjalan dan belum menggunakan database atau mekanisme persistensi permanen.

## 11. Catatan Pengembangan

Proyek dikembangkan secara bertahap dengan pendekatan pengujian untuk memeriksa operasi setiap struktur data, validasi data, dan integrasi antarkomponen aplikasi.

Pengembangan juga mencakup pengujian edge case, konsistensi antarstruktur data, serta benchmark untuk mengevaluasi performa implementasi.

Data demonstrasi sebaiknya menggunakan data simulasi, bukan data pribadi nyata.

---

**Kelompok 3 — Proyek UAS Struktur Data**
