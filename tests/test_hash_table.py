
import pytest

from models.pelanggan import Pelanggan
from structures.hash_table import HashTable


def buat_pelanggan(id_pelanggan):
    """Membuat objek pelanggan untuk keperluan pengujian."""
    return Pelanggan(
        id_pelanggan,
        "Nama " + id_pelanggan,
        "081234567890",
        "Pekanbaru"
    )


# ==========================================
# PENGUJIAN KONSTRUKTOR
# ==========================================

def test_hash_table_awal_kosong():
    tabel = HashTable()

    assert len(tabel) == 0
    assert tabel.kapasitas == 8
    assert tabel.load_factor() == 0


@pytest.mark.parametrize(
    "kapasitas",
    [0, -1, 1.5, True, "8", None]
)
def test_kapasitas_awal_tidak_valid(kapasitas):
    with pytest.raises(ValueError):
        HashTable(kapasitas_awal=kapasitas)


@pytest.mark.parametrize(
    "batas",
    [0, -0.1, 1.1, True, "0.75", None, float("nan"), float("inf")]
)
def test_batas_load_factor_tidak_valid(batas):
    with pytest.raises(ValueError):
        HashTable(batas_load_factor=batas)


# ==========================================
# PENGUJIAN TAMBAH DAN CARI
# ==========================================

def test_tambah_dan_cari_pelanggan():
    tabel = HashTable()
    pelanggan = buat_pelanggan("PLG001")

    berhasil = tabel.tambah(
        pelanggan.id_pelanggan,
        pelanggan
    )

    assert berhasil is True
    assert len(tabel) == 1
    assert tabel.cari("PLG001") is pelanggan


def test_pencarian_mengabaikan_huruf_kapital_dan_spasi():
    tabel = HashTable()
    pelanggan = buat_pelanggan("PLG002")

    tabel.tambah("PLG002", pelanggan)

    assert tabel.cari("plg002") is pelanggan
    assert tabel.cari(" PLG002 ") is pelanggan


def test_cari_pelanggan_tidak_ditemukan():
    tabel = HashTable()

    assert tabel.cari("PLG999") is None


@pytest.mark.parametrize(
    "key",
    ["", " ", None, 123]
)
def test_key_pencarian_tidak_valid(key):
    tabel = HashTable()

    with pytest.raises(ValueError):
        tabel.cari(key)


def test_menolak_data_none():
    tabel = HashTable()

    with pytest.raises(ValueError):
        tabel.tambah("PLG003", None)


# ==========================================
# PENGUJIAN DUPLIKASI ID
# ==========================================

def test_menolak_id_pelanggan_duplikat():
    tabel = HashTable()

    pelanggan_1 = buat_pelanggan("PLG004")
    pelanggan_2 = buat_pelanggan("PLG004")

    tabel.tambah("PLG004", pelanggan_1)

    with pytest.raises(ValueError):
        tabel.tambah("PLG004", pelanggan_2)

    assert len(tabel) == 1


def test_menolak_duplikat_setelah_normalisasi():
    tabel = HashTable()

    pelanggan_1 = buat_pelanggan("PLG005")
    pelanggan_2 = buat_pelanggan("PLG005")

    tabel.tambah("PLG005", pelanggan_1)

    with pytest.raises(ValueError):
        tabel.tambah(" plg005 ", pelanggan_2)

    assert len(tabel) == 1


# ==========================================
# PENGUJIAN COLLISION
# ==========================================

def test_menangani_collision():
    tabel = HashTable(kapasitas_awal=8)

    pelanggan_1 = buat_pelanggan("PLG001")
    pelanggan_2 = buat_pelanggan("PLG009")

    # Kedua ID menghasilkan indeks bucket yang sama.
    assert tabel._indeks("PLG001") == tabel._indeks("PLG009")

    tabel.tambah("PLG001", pelanggan_1)
    tabel.tambah("PLG009", pelanggan_2)

    # Kedua pelanggan tetap dapat ditemukan.
    assert tabel.cari("PLG001") is pelanggan_1
    assert tabel.cari("PLG009") is pelanggan_2

    assert len(tabel) == 2


# ==========================================
# PENGUJIAN PENGHAPUSAN
# ==========================================

def test_hapus_pelanggan():
    tabel = HashTable()
    pelanggan = buat_pelanggan("PLG006")

    tabel.tambah("PLG006", pelanggan)

    hasil = tabel.hapus("PLG006")

    assert hasil is pelanggan
    assert tabel.cari("PLG006") is None
    assert len(tabel) == 0


def test_hapus_pelanggan_yang_tidak_ditemukan():
    tabel = HashTable()

    hasil = tabel.hapus("PLG999")

    assert hasil is None
    assert len(tabel) == 0


def test_hapus_data_pertama_dalam_collision():
    tabel = HashTable(kapasitas_awal=8)

    pelanggan_1 = buat_pelanggan("PLG001")
    pelanggan_2 = buat_pelanggan("PLG009")

    tabel.tambah("PLG001", pelanggan_1)
    tabel.tambah("PLG009", pelanggan_2)

    tabel.hapus("PLG001")

    # Data kedua tidak boleh ikut terhapus.
    assert tabel.cari("PLG001") is None
    assert tabel.cari("PLG009") is pelanggan_2
    assert len(tabel) == 1


# ==========================================
# PENGUJIAN LOAD FACTOR
# ==========================================

def test_perhitungan_load_factor():
    tabel = HashTable(kapasitas_awal=8)

    for nomor in range(3):
        pelanggan = buat_pelanggan(f"PLG{nomor:03d}")
        tabel.tambah(pelanggan.id_pelanggan, pelanggan)

    assert tabel.load_factor() == 3 / 8


# ==========================================
# PENGUJIAN RESIZING
# ==========================================

def test_resizing_otomatis():
    tabel = HashTable(
        kapasitas_awal=8,
        batas_load_factor=0.75
    )

    # Tambahkan 6 pelanggan.
    # Load factor mencapai 0.75, sehingga belum resize.
    for nomor in range(6):
        pelanggan = buat_pelanggan(f"PLG{nomor:03d}")
        tabel.tambah(pelanggan.id_pelanggan, pelanggan)

    assert tabel.kapasitas == 8
    assert tabel.load_factor() == 0.75

    # Pelanggan ketujuh membuat load factor melewati 0.75.
    pelanggan_baru = buat_pelanggan("PLG006")
    tabel.tambah(
        pelanggan_baru.id_pelanggan,
        pelanggan_baru
    )

    assert tabel.kapasitas == 16
    assert len(tabel) == 7


def test_semua_data_tetap_dapat_dicari_setelah_resize():
    tabel = HashTable(
        kapasitas_awal=8,
        batas_load_factor=0.75
    )

    daftar_pelanggan = []

    # Masukkan 12 pelanggan untuk memicu resizing.
    for nomor in range(12):
        pelanggan = buat_pelanggan(f"PLG{nomor:03d}")
        daftar_pelanggan.append(pelanggan)

        tabel.tambah(
            pelanggan.id_pelanggan,
            pelanggan
        )

    # Pastikan seluruh pelanggan masih dapat ditemukan.
    for pelanggan in daftar_pelanggan:
        hasil = tabel.cari(pelanggan.id_pelanggan)

        assert hasil is pelanggan

    assert len(tabel) == 12
    assert tabel.kapasitas >= 16


def test_resize_manual():
    tabel = HashTable(kapasitas_awal=8)

    pelanggan = buat_pelanggan("PLG100")
    tabel.tambah("PLG100", pelanggan)

    tabel.resize()

    assert tabel.kapasitas == 16
    assert tabel.cari("PLG100") is pelanggan
