
class Kurir:
    def __init__(self, id_kurir, nama, no_telepon, wilayah_tugas):
        if not isinstance(id_kurir, str) or not id_kurir.strip():
            raise ValueError("ID kurir tidak boleh kosong.")

        if not isinstance(nama, str) or not nama.strip():
            raise ValueError("Nama kurir tidak boleh kosong.")

        if not isinstance(no_telepon, str) or not no_telepon.strip():
            raise ValueError("Nomor telepon tidak boleh kosong.")

        if not isinstance(wilayah_tugas, str) or not wilayah_tugas.strip():
            raise ValueError("Wilayah tugas tidak boleh kosong.")

        self.id_kurir = id_kurir.strip().upper()
        self.nama = nama.strip()
        self.no_telepon = no_telepon.strip()
        self.wilayah_tugas = wilayah_tugas.strip()

    def __str__(self):
        return (
            f"ID Kurir      : {self.id_kurir}\n"
            f"Nama          : {self.nama}\n"
            f"No. Telepon   : {self.no_telepon}\n"
            f"Wilayah Tugas : {self.wilayah_tugas}"
        )
