
class NodeBST:
    """Node untuk Binary Search Tree."""

    def __init__(self, key, paket):
        self.key = key
        self.paket = paket
        self.left = None
        self.right = None


class BinarySearchTree:
    """BST untuk mengindeks objek Paket berdasarkan ID paket."""

    def __init__(self):
        self.root = None
        self._ukuran = 0

    def __len__(self):
        return self._ukuran

    @staticmethod
    def _normalisasi_key(key):
        """Memvalidasi dan menormalisasi ID paket."""
        if not isinstance(key, str) or not key.strip():
            raise ValueError("ID paket tidak boleh kosong.")

        return key.strip().upper()

    def insert(self, paket):
        """Memasukkan objek Paket berdasarkan ID paket."""

        if paket is None or not hasattr(paket, "id_paket"):
            raise ValueError(
                "Data harus berupa objek yang memiliki atribut id_paket."
            )

        key = self._normalisasi_key(paket.id_paket)

        # Jika pohon masih kosong, node pertama menjadi root.
        if self.root is None:
            self.root = NodeBST(key, paket)
            self._ukuran += 1
            return True

        current = self.root

        while True:

            # ID harus unik.
            if key == current.key:
                raise ValueError("ID paket sudah terdaftar di BST.")

            # Masuk ke subtree kiri.
            elif key < current.key:

                if current.left is None:
                    current.left = NodeBST(key, paket)
                    self._ukuran += 1
                    return True

                current = current.left

            # Masuk ke subtree kanan.
            else:

                if current.right is None:
                    current.right = NodeBST(key, paket)
                    self._ukuran += 1
                    return True

                current = current.right
    def search(self, id_paket):
        """Mencari paket berdasarkan ID menggunakan BST."""

        key = self._normalisasi_key(id_paket)
        current = self.root

        while current is not None:

            if key == current.key:
                return current.paket

            elif key < current.key:
                current = current.left

            else:
                current = current.right

        return None
    
    def delete(self, id_paket):
        """Menghapus node BST berdasarkan ID paket."""

        key = self._normalisasi_key(id_paket)

        parent = None
        current = self.root

        # Mencari node yang akan dihapus.
        while current is not None and current.key != key:
            parent = current

            if key < current.key:
                current = current.left
            else:
                current = current.right

        # Node tidak ditemukan.
        if current is None:
            return False

        # Kasus 1 dan 2:
        # Node memiliki nol atau satu anak.
        if current.left is None or current.right is None:

            if current.left is not None:
                child = current.left
            else:
                child = current.right

            # Jika node yang dihapus adalah root.
            if parent is None:
                self.root = child

            elif parent.left is current:
                parent.left = child

            else:
                parent.right = child

        # Kasus 3:
        # Node memiliki dua anak.
        else:

            successor_parent = current
            successor = current.right

            # Mencari node terkecil pada subtree kanan.
            while successor.left is not None:
                successor_parent = successor
                successor = successor.left

            # Mengganti data node dengan data successor.
            current.key = successor.key
            current.paket = successor.paket

            # Menghapus posisi successor sebelumnya.
            if successor_parent.left is successor:
                successor_parent.left = successor.right
            else:
                successor_parent.right = successor.right

        self._ukuran -= 1
        return True

    def inorder(self):
        """Mengembalikan seluruh paket berdasarkan urutan ID terkecil."""

        hasil = []
        stack = []
        current = self.root

        while current is not None or stack:

            # Menelusuri seluruh anak kiri.
            while current is not None:
                stack.append(current)
                current = current.left

            # Mengunjungi node.
            current = stack.pop()
            hasil.append(current.paket)

            # Melanjutkan ke subtree kanan.
            current = current.right

        return hasil
