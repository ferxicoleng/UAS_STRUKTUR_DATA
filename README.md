# Sistem Manajemen Distribusi dan Pengiriman Barang

Starter project UAS Struktur Data Kelompok 3. Ini adalah implementasi awal untuk progress pertama, bukan aplikasi final.

## Fitur awal
- OOP: kelas `Paket` dan `AplikasiEkspedisi`
- Array dinamis sederhana: tambah, cari, hapus, tampilkan paket
- Queue berbasis node: enqueue, dequeue, front, tampilkan (FIFO)
- CLI: tambah/tampilkan/cari/hapus paket, antrekan, proses antrean
- Validasi sederhana ID duplikat dan berat paket

## Cara menjalankan
Pastikan Python 3 terpasang. Dari folder project, jalankan:

```bash
python main.py
```

## Struktur folder
- `models/`: kelas entitas
- `structures/`: implementasi struktur data
- `main.py`: menu CLI dan integrasi awal

## Catatan pengembangan berikutnya
1. Hubungkan Linked List sebagai riwayat status paket.
2. Hubungkan Stack untuk undo perubahan status.
3. Implementasikan BST berdasarkan ID paket.
4. Implementasikan Hash Table pelanggan dengan collision, load factor, dan resizing.
5. Implementasikan Graph lokasi, BFS, dan DFS.
6. Tambahkan kelas pelanggan, kurir, dan pengiriman.
7. Tambahkan pengujian dan benchmark 100, 1.000, dan 10.000 record.

Data yang digunakan saat demo harus data simulasi, bukan data pribadi nyata.
