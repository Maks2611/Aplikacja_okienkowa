class Node:
    def __init__(self, value):
        self.value = value
        self.next_node = None
        self.previous_node = None


class SinglyLinkedList:
    def __int__(self):
        self.head: Node | None = None
        self.tail: Node | None = None
        self._size = 0

    def add_at_beginning(self, value):
        new_node = Node(value)
        new_node.next_node = self.head
        if self.head is None:
            self.tail = new_node
        self.head = new_node
        self._size += 1

    def add_at_end(self, value):
        new_node = Node(value)
        if self.tail is None:
            self.head = new_node
        else:
            self.tail.next_node = new_node
            self.tail = new_node
        self._size += 1

    def remove_from_beginning(self):
        if self._size == 0:
            return None
        removed_value = self.head.value
        self.head = self.head.next_node
        if self.head is None:
            return None
        self._size -= 1
        return removed_value

    def remove_from_end(self):
        if self.head is None:
            return None
        if self.head == self.tail:
            removed_value = self.head.value
            self.head = None
            self.tail = None
            self._size -= 1
            return removed_value
        current = self.head
        while current.next_node != self.tail:
            current = current.next_node
        removed_value = self.tail.value
        current.next_node = None
        self.tail = current
        self._size -= 1
        return removed_value

    def remove_value(self, value):
        if self.head is None:
            return False
        if self.head.value == value:
            self.remove_from_beginning()
            return True

        current = self.head
        while current.next_node != self.head and current.next_node != value:
            current = current.next_node

        if current.next_node == self.head:
            return False

        if current.next_node == self.tail:
            self.tail = current
        current.next_node = current.next_node.next_node
        self._size -= 1
        return True