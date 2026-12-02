class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    """Linked List untuk riwayat status sebuah paket."""

    def __init__(self):
        self.head = None


    def tambah_akhir(self, data):
        node_baru = Node(data)
        if self.head is None:
            self.head = node_baru
            return
        current = self.head
        while current.next is not None:
            current = current.next
        current.next = node_baru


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
