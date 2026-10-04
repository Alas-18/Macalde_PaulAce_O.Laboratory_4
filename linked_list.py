class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def insert_at_beginning(self, data):
        new_node = Node(data)
        if self.head:
            new_node.next = self.head
            self.head = new_node
        else:
            self.head = new_node
            self.tail = new_node

    def insert_at_end(self, data):
        new_node = Node(data)
        if self.head:
            self.tail.next = new_node
            self.tail = new_node
        else:
            self.tail = new_node
            self.head = new_node

    def search(self, data):
        current_node = self.head
        while current_node:
            if current_node.data == data:
                return True
            current_node = current_node.next
        return False

    def to_list(self):
        values = []
        current_node = self.head
        while current_node:
            values.append(current_node.data)
            current_node = current_node.next
        return values

    def remove_beginning(self):
        if not self.head:
            return None
        removed_node = self.head
        self.head = self.head.next
        if not self.head:
            self.tail = None
        return removed_node.data

    def remove_at_end(self):
        if not self.head:
            return None
        if self.head is self.tail:
            removed_node = self.head
            self.head = None
            self.tail = None
            return removed_node.data
        current_node = self.head
        while current_node.next is not self.tail:
            current_node = current_node.next
        removed_node = self.tail
        current_node.next = None
        self.tail = current_node
        return removed_node.data

    def remove_at(self, data):
        if not self.head:
            return None
        if self.head.data == data:
            return self.remove_beginning()
        previous_node = self.head
        current_node = self.head.next
        while current_node:
            if current_node.data == data:
                previous_node.next = current_node.next
                if current_node is self.tail:
                    self.tail = previous_node
                return current_node.data
            previous_node = current_node
            current_node = current_node.next
        return None

    def insert_after(self, nodedata, data):
        current_node = self.head
        while current_node:
            if current_node.data == nodedata:
                new_node = Node(data)
                new_node.next = current_node.next
                current_node.next = new_node
                if current_node is self.tail:
                    self.tail = new_node
                return True
            current_node = current_node.next
        return False