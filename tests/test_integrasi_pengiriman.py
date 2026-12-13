import pytest

from main import AplikasiEkspedisi
from models.paket import Paket
from models.lokasi import Lokasi
from models.kurir import Kurir


def buat_aplikasi():
    app = AplikasiEkspedisi()

    app.daftarkan_lokasi(
        Lokasi("L001", "Pekanbaru", "Jl. Sudirman")
    )
    app.daftarkan_lokasi(
        Lokasi("L002", "Dumai", "Jl. Merdeka")
    )
    app.daftarkan_lokasi(
        Lokasi("L003", "Medan", "Jl. Gatot Subroto")
    )

    app.hubungkan_lokasi("L001", "L002")
    app.hubungkan_lokasi("L002", "L003")

    app.paket.tambah(
        Paket("PKT001", "Laptop", 2, "Medan")
    )

    app.daftarkan_kurir(
        Kurir("K001", "Andi", "08123456789", "Sumatera")
    )

    return app


def test_integrasi_pengiriman_dengan_rute_dan_kurir():
    app = buat_aplikasi()

    pengiriman = app.buat_pengiriman(
        "PG001",
        "PKT001",
        "L001",
        "K001"
    )

    assert pengiriman.id_pengiriman == "PG001"
    assert pengiriman.paket is app.paket.cari("PKT001")
    assert pengiriman.kurir is app.kurir["K001"]

    assert pengiriman.rute == [
        "PEKANBARU",
        "DUMAI",
        "MEDAN"
    ]

    assert app.cari_pengiriman("PG001") is pengiriman


def test_pengiriman_tanpa_kurir():
    app = buat_aplikasi()

    pengiriman = app.buat_pengiriman(
        "PG002",
        "PKT001",
        "L001"
    )

    assert pengiriman.kurir is None


def test_pengiriman_tidak_memiliki_rute():
    app = buat_aplikasi()

    app.graph.hapus_jalur("DUMAI", "MEDAN")

    with pytest.raises(ValueError):
        app.buat_pengiriman(
            "PG003",
            "PKT001",
            "L001"
        )


def test_pengiriman_paket_tidak_ditemukan():
    app = buat_aplikasi()

    with pytest.raises(ValueError):
        app.buat_pengiriman(
            "PG004",
            "PKT999",
            "L001"
        )


def test_pengiriman_tujuan_belum_terdaftar():
    app = AplikasiEkspedisi()

    app.daftarkan_lokasi(
        Lokasi("L001", "Pekanbaru", "Jl. Sudirman")
    )

    app.paket.tambah(
        Paket("PKT002", "Monitor", 3, "Jakarta")
    )

    with pytest.raises(ValueError):
        app.buat_pengiriman(
            "PG005",
            "PKT002",
            "L001"
        )


def test_menolak_id_pengiriman_duplikat():
    app = buat_aplikasi()

    app.buat_pengiriman("PG006", "PKT001", "L001")

    with pytest.raises(ValueError):
        app.buat_pengiriman("PG006", "PKT001", "L001")


def test_menolak_lokasi_duplikat():
    app = buat_aplikasi()

    with pytest.raises(ValueError):
        app.daftarkan_lokasi(
            Lokasi("L001", "Jakarta", "Jl. Sudirman")
        )


def test_menolak_kurir_duplikat():
    app = buat_aplikasi()

    with pytest.raises(ValueError):
        app.daftarkan_kurir(
            Kurir("K001", "Budi", "081111111", "Sumatera")
        )