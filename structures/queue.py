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
