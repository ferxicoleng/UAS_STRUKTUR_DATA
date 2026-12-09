class Queue:
    """Queue berbasis node untuk antrean pengiriman (FIFO)."""
    class Node:
        def __init__(self, data):
            self.data = data
            self.next = None

    def __init__(self):
        self.front_node = None
        self.rear_node = None
        self._size = 0

    def enqueue(self, data):
        node_baru = self.Node(data)
        if self.rear_node is None:
            self.front_node = self.rear_node = node_baru
        else:
            self.rear_node.next = node_baru
            self.rear_node = node_baru
        self._size += 1

    def dequeue(self):
        if self.front_node is None:
            return None
        data = self.front_node.data
        self.front_node = self.front_node.next
        if self.front_node is None:
            self.rear_node = None
        self._size -= 1
        return data

    def front(self):
        return None if self.front_node is None else self.front_node.data

    def is_empty(self):
        return self.front_node is None

    def tampilkan(self):
        hasil = []
        current = self.front_node
        while current is not None:
            hasil.append(current.data)
            current = current.next
        return hasil

    def enqueue_depan(self, data):
        """Memasukkan data ke posisi paling depan antrean."""
        node_baru = self.Node(data)
        node_baru.next = self.front_node
        self.front_node = node_baru

        if self.rear_node is None:
            self.rear_node = node_baru

        self._size += 1


    def hapus(self, data):
        """Menghapus data tertentu dari antrean."""
        current = self.front_node
        previous = None

        while current is not None:
            if current.data is data:
                if previous is None:
                    self.front_node = current.next
                else:
                    previous.next = current.next

                if current is self.rear_node:
                    self.rear_node = previous

                self._size -= 1

                if self.front_node is None:
                    self.rear_node = None

                return True

            previous = current
            current = current.next

        return False
