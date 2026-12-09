
from structures.linked_list import LinkedList


class Paket:
    """Entitas paket dalam sistem ekspedisi."""

    # Daftar status resmi
    CREATED = "Created"
    WAITING = "Waiting for Pickup"
    SORTING = "Sorting"
    IN_TRANSIT = "In Transit"
    ARRIVED = "Arrived at Drop Point"
    OUT_FOR_DELIVERY = "Out for Delivery"
    COMPLETED = "Completed"
    CANCELLED = "Cancelled"

    SEMUA_STATUS = (
        CREATED,
        WAITING,
        SORTING,
        IN_TRANSIT,
        ARRIVED,
        OUT_FOR_DELIVERY,
        COMPLETED,
        CANCELLED
    )

    # Aturan perpindahan status normal
    TRANSISI_DIIZINKAN = {  
        CREATED: (WAITING, CANCELLED),
        WAITING: (SORTING, CANCELLED),
        SORTING: (IN_TRANSIT, CANCELLED),
        IN_TRANSIT: (ARRIVED,),
        ARRIVED: (OUT_FOR_DELIVERY,),
        OUT_FOR_DELIVERY: (COMPLETED,),
        COMPLETED: (),
        CANCELLED: ()
    }

    # Status yang masih mengizinkan perubahan tujuan
    STATUS_TUJUAN_DAPAT_DIUBAH = (
        CREATED,
        WAITING,
        SORTING
    )

    # Aturan khusus untuk Undo satu langkah status
    TRANSISI_UNDO = {
        WAITING: CREATED,
        SORTING: WAITING
    }

    def __init__(self, id_paket, deskripsi, berat, tujuan,
                 status=CREATED):

        if not id_paket.strip():
            raise ValueError("ID paket tidak boleh kosong.")

        if berat <= 0:
            raise ValueError("Berat harus lebih dari 0 kg.")

        if status != self.CREATED:
            raise ValueError(
                "Paket baru harus dimulai dengan status Created."
            )

        self.id_paket = id_paket.strip().upper()
        self.deskripsi = deskripsi.strip()
        self.berat = float(berat)
        self.tujuan = tujuan.strip()
        self.status = self.CREATED

        # Linked List menyimpan riwayat status
        self.riwayat_status = LinkedList()
        self.riwayat_status.tambah_akhir(self.status)

    def ubah_status(self, status_baru):
        """Mengubah status hanya jika transisinya diizinkan."""

        if status_baru not in self.SEMUA_STATUS:
            raise ValueError("Status tidak dikenal.")

        if status_baru == self.status:
            return False

        status_diizinkan = self.TRANSISI_DIIZINKAN[self.status]

        if status_baru not in status_diizinkan:
            raise ValueError(
                f"Transisi status tidak diizinkan: "
                f"{self.status} -> {status_baru}"
            )

        self.status = status_baru
        self.riwayat_status.tambah_akhir(status_baru)

        return True

    def pulihkan_status(self, status_lama):
        """Mengembalikan satu langkah status melalui Undo."""

        if self.TRANSISI_UNDO.get(self.status) != status_lama:
            raise ValueError(
                "Status ini tidak dapat dikembalikan melalui Undo."
            )

        self.status = status_lama
        self.riwayat_status.tambah_akhir(status_lama)

        return True

    def ubah_tujuan(self, tujuan_baru):
        """Mengubah tujuan tanpa mengubah tahapan pengiriman."""

        tujuan_baru = tujuan_baru.strip()

        if not tujuan_baru:
            raise ValueError("Tujuan tidak boleh kosong.")

        if self.status not in self.STATUS_TUJUAN_DAPAT_DIUBAH:
            raise ValueError(
                f"Tujuan tidak dapat diubah karena paket "
                f"berstatus {self.status}."
            )

        if tujuan_baru == self.tujuan:
            return False

        self.tujuan = tujuan_baru

        return True

    def pulihkan_tujuan(self, tujuan_lama, status_lama=None):
        """Mengembalikan tujuan melalui Undo."""

        if self.status not in self.STATUS_TUJUAN_DAPAT_DIUBAH:
            raise ValueError(
                "Perubahan tujuan tidak dapat dibatalkan "
                "pada tahap pengiriman ini."
            )

        self.tujuan = tujuan_lama

        return True

    def batalkan(self):
        """Membatalkan paket sebelum memasuki In Transit."""

        return self.ubah_status(self.CANCELLED)

    def __str__(self):
        return (
            f"{self.id_paket} | {self.deskripsi} | "
            f"{self.berat:g} kg | Tujuan: {self.tujuan} | "
            f"Status: {self.status}"
        )
