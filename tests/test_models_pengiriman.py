import pytest

import models.pengiriman
from models.kurir import Kurir
from models.lokasi import Lokasi
from models.paket import Paket


def buat_data():
    paket = Paket(
        "PKT001",
        "Laptop",
        2,
        "Medan"
    )

    asal = Lokasi(
        "L001",
        "Pekanbaru",
        "Jl. Sudirman"
    )

    tujuan = Lokasi(
        "L002",
        "Medan",
        "Jl. Gatot Subroto"
    )

    kurir = Kurir(
        "K001",
        "Andi",
        "08123456789",
        "Sumatera"
    )

    return paket, asal, tujuan, kurir


def test_membuat_lokasi():
    lokasi = Lokasi("L001", "Pekanbaru", "Jl. Sudirman")

    assert lokasi.id_lokasi == "L001"
    assert lokasi.nama_lokasi == "PEKANBARU"
    assert lokasi.alamat == "Jl. Sudirman"


def test_lokasi_tidak_valid():
    with pytest.raises(ValueError):
        Lokasi("", "Pekanbaru", "Jl. Sudirman")

    with pytest.raises(ValueError):
        Lokasi("L001", "", "Jl. Sudirman")

    with pytest.raises(ValueError):
        Lokasi("L001", "Pekanbaru", "")


def test_membuat_pengiriman():
    paket, asal, tujuan, kurir = buat_data()

    pengiriman = models.pengiriman.Pengiriman(
        "PG001",
        paket,
        asal,
        tujuan,
        kurir
    )

    assert pengiriman.id_pengiriman == "PG001"
    assert pengiriman.paket is paket
    assert pengiriman.lokasi_asal is asal
    assert pengiriman.lokasi_tujuan is tujuan
    assert pengiriman.kurir is kurir
    assert pengiriman.rute == []


def test_pengiriman_tanpa_kurir():
    paket, asal, tujuan, _ = buat_data()

    pengiriman = models.pengiriman.Pengiriman(
        "PG001",
        paket,
        asal,
        tujuan
    )

    assert pengiriman.kurir is None


def test_pengiriman_data_tidak_valid():
    paket, asal, tujuan, kurir = buat_data()

    with pytest.raises(ValueError):
        models.pengiriman.Pengiriman("", paket, asal, tujuan)

    with pytest.raises(ValueError):
        models.pengiriman.Pengiriman("PG001", "PKT001", asal, tujuan)

    with pytest.raises(ValueError):
        models.pengiriman.Pengiriman("PG001", paket, "Pekanbaru", tujuan)

    with pytest.raises(ValueError):
        models.pengiriman.Pengiriman("PG001", paket, asal, tujuan, "Andi")


def test_lokasi_asal_dan_tujuan_tidak_boleh_sama():
    paket, asal, _, _ = buat_data()

    with pytest.raises(ValueError):
        models.pengiriman.Pengiriman(
            "PG001",
            paket,
            asal,
            asal
        )


def test_atur_rute():
    paket, asal, tujuan, kurir = buat_data()

    pengiriman = models.pengiriman.Pengiriman(
        "PG001",
        paket,
        asal,
        tujuan,
        kurir
    )

    hasil = pengiriman.atur_rute([
        "Pekanbaru",
        "Dumai",
        "Medan"
    ])

    assert hasil is True
    assert pengiriman.rute == [
        "PEKANBARU",
        "DUMAI",
        "MEDAN"
    ]


def test_atur_rute_tidak_dimulai_dari_asal():
    paket, asal, tujuan, kurir = buat_data()

    pengiriman = models.pengiriman.Pengiriman(
        "PG001",
        paket,
        asal,
        tujuan,
        kurir
    )

    with pytest.raises(ValueError):
        pengiriman.atur_rute([
            "Dumai",
            "Medan"
        ])


def test_atur_rute_tidak_berakhir_di_tujuan():
    paket, asal, tujuan, kurir = buat_data()

    pengiriman = models.pengiriman.Pengiriman(
        "PG001",
        paket,
        asal,
        tujuan,
        kurir
    )

    with pytest.raises(ValueError):
        pengiriman.atur_rute([
            "Pekanbaru",
            "Dumai"
        ])


def test_status_pengiriman_mengikuti_paket():
    paket, asal, tujuan, kurir = buat_data()

    pengiriman = models.pengiriman.Pengiriman(
        "PG001",
        paket,
        asal,
        tujuan,
        kurir
    )

    paket.ubah_status(Paket.WAITING)

    assert pengiriman.paket.status == Paket.WAITING