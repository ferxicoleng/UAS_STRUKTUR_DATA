# Sistem Manajemen Distribusi dan Pengiriman Barang

Proyek UAS Struktur Data Kelompok 3. Aplikasi CLI ini mensimulasikan pengelolaan paket dan tahapan proses pengiriman.

## Fitur saat ini
- OOP: kelas `Paket` dan `AplikasiEkspedisi`.
- Array dinamis: menyimpan, mencari, menambah, dan menghapus data paket.
- Queue berbasis linked node: antrean paket FIFO dari `Waiting for Pickup` menuju `Sorting`.
- Stack berbasis linked node: Undo perubahan terakhir dengan prinsip LIFO.
- Undo per paket: ketika paket masuk `In Transit`, riwayat Undo paket tersebut dibuang tanpa menghapus riwayat paket lain.
- Linked List: menyimpan riwayat perubahan status setiap paket, termasuk catatan ketika status dipulihkan melalui Undo.
- Pembatalan terminal: paket menjadi `Cancelled`, dikeluarkan dari antrean jika sedang menunggu, tetapi data paket tetap tersimpan.
- Pengiriman: transisi eksplisit dari `Sorting` ke `In Transit`.

## Status paket

`Created` -> `Waiting for Pickup` -> `Sorting` -> `In Transit` -> `Arrived at Drop Point` -> `Out for Delivery` -> `Completed`.

Paket juga dapat dibatalkan sebelum `In Transit`. Status `Cancelled` dan `Completed` bersifat terminal.

## Menjalankan aplikasi

Dari folder utama proyek:

```bash
py main.py
```

## Menjalankan pengujian

Pastikan pytest sudah terpasang:

```bash
py -m pip install pytest
py -m pytest -v
```

## Struktur folder

- `models/`: model entitas paket.
- `structures/`: implementasi Array, Queue, Stack, dan Linked List.
- `tests/`: pengujian unit dan integrasi.
- `main.py`: menu CLI dan integrasi sistem.

Data demonstrasi harus berupa data simulasi, bukan data pribadi nyata.
