
class Pelanggan:
    def __init__(self, id_pelanggan, nama, no_telepon, alamat):
        if not isinstance(id_pelanggan, str) or not id_pelanggan.strip():
            raise ValueError("ID pelanggan tidak boleh kosong.")

        if not isinstance(nama, str) or not nama.strip():
            raise ValueError("Nama pelanggan tidak boleh kosong.")

        if not isinstance(no_telepon, str) or not no_telepon.strip():
            raise ValueError("Nomor telepon tidak boleh kosong.")

        if not isinstance(alamat, str) or not alamat.strip():
            raise ValueError("Alamat tidak boleh kosong.")

        self.id_pelanggan = id_pelanggan.strip().upper()
        self.nama = nama.strip()
        self.no_telepon = no_telepon.strip()
        self.alamat = alamat.strip()

    def __str__(self):
        return (
            f"ID Pelanggan : {self.id_pelanggan}\n"
            f"Nama         : {self.nama}\n"
            f"No. Telepon  : {self.no_telepon}\n"
            f"Alamat       : {self.alamat}"
        )
