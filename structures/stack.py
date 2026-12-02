class Stack:
    """Stack berbasis node untuk menyimpan perubahan status (LIFO)."""
    class Node:
        def __init__(self, data, next_node=None):
            self.data = data
            self.next = next_node

    def __init__(self):
        self.top = None
        self._size = 0

    def push(self, data):
        self.top = self.Node(data, self.top)
        self._size += 1

    def pop(self):
        if self.top is None:
            return None
        data = self.top.data
        self.top = self.top.next
        self._size -= 1
        return data

    def peek(self):
        return None if self.top is None else self.top.data

    def is_empty(self):
        return self.top is None
