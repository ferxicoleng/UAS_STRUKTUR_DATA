class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    """Linked List untuk riwayat status sebuah paket."""

    def __init__(self):
        self.head = None
        self.tail = None
        self.ukuran = 0


    def tambah_akhir(self, data):
        node_baru = Node(data)

        if self.head is None:
            self.head = node_baru
            self.tail = node_baru
        else:
            self.tail.next = node_baru
            self.tail = node_baru
        self.ukuran += 1    


    def cari(self, data):
        current = self.head
        while current is not None:
            if current.data == data:
                return current
            current = current.next
        return None


    def hapus(self, data):
        current = self.head
        previous = None
        while current is not None:
            if current.data == data:
                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next

                if current == self.tail:
                    self.tail = previous
                self.ukuran -= 1
                return True
            previous = current
            current = current.next
        return False


    def tampilkan(self):
        hasil = []
        current = self.head
        while current is not None:
            hasil.append(current.data)
            current = current.next
        return hasil
    
    def hapus_semua(self):
        self.head = None
        self.tail = None
        self.ukuran = 0

    def __len__(self):
        return self.ukuran
