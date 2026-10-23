class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Queue:
    """
    Queue implemented using a singly linked list.
    We enqueue at the TAIL and dequeue from the HEAD, so both
    operations are O(1) -- no traversal needed.
    """

    def __init__(self):
        self.head = None  # front of the queue (next to be dequeued)
        self.tail = None  # back of the queue (most recently enqueued)
        self._size = 0

    def enqueue(self, data):
        new_node = Node(data)
        if self.tail is None:
            self.head = self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self._size += 1

    def dequeue(self):
        if not self.head:
            return None
        dequeued_node = self.head
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        self._size -= 1
        return dequeued_node.data

    def peek(self):
        if not self.head:
            return None
        return self.head.data

    def is_empty(self):
        return self.head is None

    def size(self):
        return self._size

    def to_list(self):
        """Returns values front-to-back, e.g. [front, ..., back]."""
        values = []
        current_node = self.head
        while current_node:
            values.append(current_node.data)
            current_node = current_node.next
        return values