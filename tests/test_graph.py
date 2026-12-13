
import pytest

from structures.graph import Graph


def buat_graph():
    graph = Graph()

    graph.tambah_lokasi("Pekanbaru")
    graph.tambah_lokasi("Dumai")
    graph.tambah_lokasi("Padang")
    graph.tambah_lokasi("Medan")

    return graph


def test_tambah_lokasi():
    graph = Graph()

    assert graph.tambah_lokasi("Pekanbaru") is True
    assert graph.tambah_lokasi("Pekanbaru") is False

    assert len(graph) == 1


def test_tambah_lokasi_tidak_valid():
    graph = Graph()

    with pytest.raises(ValueError):
        graph.tambah_lokasi("")

    with pytest.raises(ValueError):
        graph.tambah_lokasi(None)


def test_tambah_jalur():
    graph = buat_graph()

    assert graph.tambah_jalur("Pekanbaru", "Dumai") is True

    assert "DUMAI" in graph.tetangga("Pekanbaru")
    assert "PEKANBARU" in graph.tetangga("Dumai")


def test_tambah_jalur_duplikat():
    graph = buat_graph()

    graph.tambah_jalur("Pekanbaru", "Dumai")

    assert graph.tambah_jalur("Pekanbaru", "Dumai") is False


def test_tambah_jalur_lokasi_tidak_ditemukan():
    graph = buat_graph()

    with pytest.raises(ValueError):
        graph.tambah_jalur("Pekanbaru", "Jakarta")


def test_tambah_jalur_dengan_diri_sendiri():
    graph = buat_graph()

    with pytest.raises(ValueError):
        graph.tambah_jalur("Pekanbaru", "Pekanbaru")


def test_hapus_jalur():
    graph = buat_graph()

    graph.tambah_jalur("Pekanbaru", "Dumai")

    assert graph.hapus_jalur("Pekanbaru", "Dumai") is True

    assert graph.tetangga("Pekanbaru") == []
    assert graph.tetangga("Dumai") == []


def test_hapus_jalur_tidak_ada():
    graph = buat_graph()

    assert graph.hapus_jalur("Pekanbaru", "Dumai") is False


def test_hapus_lokasi():
    graph = buat_graph()

    graph.tambah_jalur("Pekanbaru", "Dumai")
    graph.tambah_jalur("Pekanbaru", "Padang")

    assert graph.hapus_lokasi("Pekanbaru") is True

    assert len(graph) == 3
    assert "PEKANBARU" not in graph.adjacency_list
    assert "PEKANBARU" not in graph.tetangga("Dumai")
    assert "PEKANBARU" not in graph.tetangga("Padang")


def test_hapus_lokasi_tidak_ditemukan():
    graph = buat_graph()

    assert graph.hapus_lokasi("Jakarta") is False


def test_tetangga_lokasi():
    graph = buat_graph()

    graph.tambah_jalur("Pekanbaru", "Dumai")
    graph.tambah_jalur("Pekanbaru", "Padang")

    hasil = graph.tetangga("Pekanbaru")

    assert hasil == ["DUMAI", "PADANG"]


def test_tetangga_lokasi_tidak_ditemukan():
    graph = buat_graph()

    with pytest.raises(ValueError):
        graph.tetangga("Jakarta")


def test_tampilkan_graph():
    graph = buat_graph()

    graph.tambah_jalur("Pekanbaru", "Dumai")
    graph.tambah_jalur("Dumai", "Medan")

    hasil = graph.tampilkan_graph()

    assert hasil["PEKANBARU"] == ["DUMAI"]
    assert hasil["DUMAI"] == ["PEKANBARU", "MEDAN"]


def test_tampilkan_graph_tidak_mengubah_data_asli():
    graph = buat_graph()

    graph.tambah_jalur("Pekanbaru", "Dumai")

    hasil = graph.tampilkan_graph()
    hasil["PEKANBARU"].clear()

    assert graph.tetangga("Pekanbaru") == ["DUMAI"]

def test_bfs():
    graph = buat_graph()

    graph.tambah_jalur("Pekanbaru", "Dumai")
    graph.tambah_jalur("Pekanbaru", "Padang")
    graph.tambah_jalur("Dumai", "Medan")

    hasil = graph.bfs("Pekanbaru")

    assert hasil == [
        "PEKANBARU",
        "DUMAI",
        "PADANG",
        "MEDAN"
    ]


def test_bfs_lokasi_tidak_ditemukan():
    graph = buat_graph()

    with pytest.raises(ValueError):
        graph.bfs("Jakarta")


def test_bfs_graph_terputus():
    graph = buat_graph()

    graph.tambah_jalur("Pekanbaru", "Dumai")

    hasil = graph.bfs("Pekanbaru")

    assert hasil == ["PEKANBARU", "DUMAI"]

def test_dfs():
    graph = buat_graph()

    graph.tambah_jalur("Pekanbaru", "Dumai")
    graph.tambah_jalur("Pekanbaru", "Padang")
    graph.tambah_jalur("Dumai", "Medan")

    hasil = graph.dfs("Pekanbaru")

    assert hasil == [
        "PEKANBARU",
        "DUMAI",
        "MEDAN",
        "PADANG"
    ]


def test_dfs_lokasi_tidak_ditemukan():
    graph = buat_graph()

    with pytest.raises(ValueError):
        graph.dfs("Jakarta")


def test_dfs_graph_terputus():
    graph = buat_graph()

    graph.tambah_jalur("Pekanbaru", "Dumai")

    hasil = graph.dfs("Pekanbaru")

    assert hasil == ["PEKANBARU", "DUMAI"]

def test_rute_terpendek():
    graph = buat_graph()

    graph.tambah_jalur("Pekanbaru", "Dumai")
    graph.tambah_jalur("Dumai", "Medan")
    graph.tambah_jalur("Pekanbaru", "Padang")
    graph.tambah_jalur("Padang", "Medan")

    hasil = graph.rute_terpendek("Pekanbaru", "Medan")

    assert hasil == [
        "PEKANBARU",
        "DUMAI",
        "MEDAN"
    ]


def test_rute_terpendek_lokasi_tidak_terhubung():
    graph = buat_graph()

    graph.tambah_jalur("Pekanbaru", "Dumai")

    hasil = graph.rute_terpendek("Pekanbaru", "Medan")

    assert hasil is None


def test_rute_terpendek_lokasi_tidak_ditemukan():
    graph = buat_graph()

    with pytest.raises(ValueError):
        graph.rute_terpendek("Pekanbaru", "Jakarta")