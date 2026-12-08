from locale import currency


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
        if self.tail is None:
            return None
        removed_value = self.tail.value
        if self.head == self.tail:
            self.head = self.tail = None
        else:
            current = self.head
            while current.next_node != self.tail:
                current = current.next_node
            current.next_node = None
            self.tail = current
        self._size -= 1
        return removed_value

    def remove_from_end(self) -> int | None:
        if self.tail is None:
            return None
        removed_value = self.tail.value
        if self.head == self.tail:
            self.head = self.tail = None
        else:
            current = self.head
            while current.next_node != self.tail:
                current = current.next_node
            current.next_node = None
            self.tail = current
        self._size -= 1
        return removed_value

    def remove_value(self, value):
        previous = None
        current = self.head
        while current and current.value != value:
            previous = current
            current = current.next_node

        if current is None:
            return False

        if previous:
            previous.next_node = current.next_node
        else:
            self.head = current.next_node

        if current.next_node is None:
            self.tail = previous

        self._size -= 1
        return True

    def find(self, value):
        current = self.head
        while current:
            if current.value == value:
                return current
            current = current.next_node
        return None

    def count_elements(self):
        return self._size

    def display(self):
        elements = []
        current = self.head
        while current:
            elements.append(str(current.value))
            current = current.next_node
        print(" -> ".join(elements) if elements else "Lista jest pusta")

class DoublyLinkedList:
    def __init__(self):
        self.head: Node | None = None
        self.tail: Node | None = None
        self._size = 0

    def add_at_beginning(self, value):
        new_node = Node(value)
        new_node.next_node = self.head
        if self.head is None:
            self.tail = new_node
        else:
            self.head.previous_node = new_node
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
        if self.head is None:
            return None
        removed_value = self.head.value
        self.head = self.head.next_node
        if self.head is None:
            self.tail = None
        else:
            self.head.previous_node = None
        self._size -= 1
        return removed_value

    def remove_from_end(self):
        if self.tail is None:
            return None
        removed_value = self.tail.value
        self.tail = self.tail.previous_node
        if self.tail is None:
            self.head = None
        else:
            self.tail.next_node = None
        self._size -= 1
        return removed_value

    def remove_value(self, value):
        current = self.head
        while current and current.value != value:
            current = current.next_node

        if current is None:
            return False

        if current.previous_node:
            current.previous_node.next_node = current.next_node
        else:
            self.head = current.next_node

        if current.next_node:
            current.next_node.previous_node = current.previous_node
        else:
            self.tail = current.previous_node

        self._size -= 1
        return True

    def find(self, value):
        current = self.head
        while current:
            if current.value == value:
                return current
            current = current.next_node
        return None

    def count_elements(self):
        return self._size

    def display(self):
        elements = []
        current = self.head
        while current:
            elements.append(str(current.value))
            current = current.next_node
        print(" <-> ".join(elements) if elements else "Lista jest pusta")