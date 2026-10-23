class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Stack:
    """
    Stack implemented using a singly linked list.
    The head of the list is the TOP of the stack, so push/pop/peek
    are all O(1) -- no traversal needed.
    """

    def __init__(self):
        self.top = None
        self._size = 0

    def push(self, data):
        new_node = Node(data)
        new_node.next = self.top
        self.top = new_node
        self._size += 1

    def pop(self):
        if not self.top:
            return None
        popped_node = self.top
        self.top = self.top.next
        self._size -= 1
        return popped_node.data

    def peek(self):
        if not self.top:
            return None
        return self.top.data

    def is_empty(self):
        return self.top is None

    def size(self):
        return self._size

    def to_list(self):
        """Returns values top-to-bottom, e.g. [top, ..., bottom]."""
        values = []
        current_node = self.top
        while current_node:
            values.append(current_node.data)
            current_node = current_node.next
        return values