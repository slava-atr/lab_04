class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class Queue:
    def __init__(self):
        self._head = None
        self._tail = None
        self._size = 0

    def enqueue(self, value):
        node = Node(value)

        if self._tail is None:
            self._head = node
            self._tail = node
        else:
            self._tail.next = node
            self._tail = node

        self._size += 1

    def dequeue(self):
        if self._head is None:
            raise IndexError("Очередь пуста")
        
        value = self._head.value
        self._head = self._head.next
        if self._head is None:
            self._tail = None
            
        self._size -= 1
        return value

    def peek(self):
        if self._head is None:
            raise IndexError("Очередь пуста")
        return self._head.value

    def __len__(self):
        return self._size

    def __bool__(self):
        return self._size > 0