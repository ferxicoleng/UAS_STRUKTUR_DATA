
from main import AplikasiEkspedisi
from models.pelanggan import Pelanggan


def buat_pelanggan(id_pelanggan):
    return Pelanggan(
        id_pelanggan,
        "Nama " + id_pelanggan,
        "081234567890",
        "Pekanbaru"
    )


def test_tambah_dan_cari_pelanggan():
    aplikasi = AplikasiEkspedisi()
    pelanggan = buat_pelanggan("PLG001")

    hasil = aplikasi.tambah_pelanggan(pelanggan)

    assert hasil is pelanggan
    assert aplikasi.pelanggan.cari("PLG001") is pelanggan
    assert len(aplikasi.pelanggan) == 1


def test_pencarian_pelanggan_tidak_mengabaikan_id():
    aplikasi = AplikasiEkspedisi()
    pelanggan = buat_pelanggan("PLG002")

    aplikasi.tambah_pelanggan(pelanggan)

    hasil = aplikasi.cari_pelanggan("plg002")

    assert hasil is pelanggan


def test_menolak_pelanggan_duplikat():
    aplikasi = AplikasiEkspedisi()

    pelanggan_1 = buat_pelanggan("PLG003")
    pelanggan_2 = buat_pelanggan("PLG003")

    aplikasi.tambah_pelanggan(pelanggan_1)
    hasil = aplikasi.tambah_pelanggan(pelanggan_2)

    assert hasil is None
    assert len(aplikasi.pelanggan) == 1


def test_hapus_pelanggan():
    aplikasi = AplikasiEkspedisi()
    pelanggan = buat_pelanggan("PLG004")

    aplikasi.tambah_pelanggan(pelanggan)

    berhasil = aplikasi.hapus_pelanggan("PLG004")

    assert berhasil is True
    assert aplikasi.pelanggan.cari("PLG004") is None
    assert len(aplikasi.pelanggan) == 0


def test_hapus_pelanggan_tidak_ditemukan():
    aplikasi = AplikasiEkspedisi()

    berhasil = aplikasi.hapus_pelanggan("PLG999")

    assert berhasil is False
    assert len(aplikasi.pelanggan) == 0
