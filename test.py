class Node:
    def __init__(self, value):
        self.value = value
        self.next_node = None
        self.previous_node = None

class SinglyLinkedList:
    def __init__(self):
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
            self.tail = None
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

    def remove_value(self, value):
        previous = None
        current = self.head
        while current and current.value != value:
            previous = current
            current = current.next_node

        if current is None:
            return None

        removed_value = current.value
        if previous:
            previous.next_node = current.next_node
        else:
            self.head = current.next_node

        if current.next_node is None:
            self.tail = previous

        self._size -= 1
        return removed_value

    def find(self, value):
        current = self.head
        while current:
            if current.value == value:
                return current
            current = current.next_node
        return None

    def to_list(self):
        result = []
        current = self.head
        while current:
            result.append(current.value)
            current = current.next_node
        return result

    def count_elements(self):
        return self._size

    def display(self):
        elements = [str(val) for val in self.to_list()]
        print(" -> ".join(elements) if elements else "Lista jest pusta")

class DoublyLinkedList(SinglyLinkedList):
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
        new_node.previous_node = self.tail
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
            self.head = None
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
            return None
        removed_value = current.value
        if current.previous_node:
            current.previous_node.next_node = current.next_node
        else:
            self.head = current.next_node

        if current.next_node:
            current.next_node.previous_node = current.previous_node
        else:
            self.tail = current.previous_node

        self._size -= 1
        return removed_value

    def to_list_reverse(self):
        result = []
        current = self.tail
        while current:
            result.append(current.value)
            current = current.previous_node
        return result

class CircularSinglyLinkedList(SinglyLinkedList):
    def add_at_beginning(self, value):
        new_node = Node(value)
        if self.head is None:
            self.tail = new_node
        else:
            new_node.next_node = self.head
        self.head = new_node
        self.tail.next_node = self.head
        self._size += 1

    def add_at_end(self, value):
        new_node = Node(value)
        if self.tail is None:
            self.head = new_node
        else:
            self.tail.next_node = new_node
        self.tail = new_node
        self.tail.next_node = self.head
        self._size += 1

    def remove_from_beginning(self):
        if self.head is None:
            return None
        removed_value = self.head.value
        if self.head == self.tail:
            self.head = self.tail = None
        else:
            self.head = self.head.next_node
            self.tail.next_node = self.head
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
            self.tail = current
            self.tail.next_node = self.head
        self._size -= 1
        return removed_value

    def remove_value(self, value):
        if self.head is None:
            return None

        previous = self.tail
        current = self.head
        while True:
            if current.value == value:
                break
            previous = current
            current = current.next_node
            if current == self.head:
                return None
        removed_value = current.value
        if self.head == self.tail:
            self.head = self.tail = None
        else:
            previous.next_node = current.next_node
            if current == self.head:
                self.head = current.next_node
            if current == self.tail:
                self.tail = previous

        self._size -= 1
        return removed_value

    def find(self, value):
        if self.head is None:
            return None
        current = self.head
        while True:
            if current.value == value:
                return current
            current = current.next_node
            if current == self.head:
                break
        return None

    def to_list(self):
        if self.head is None:
            return []
        result = []
        current = self.head
        while True:
            result.append(current.value)
            current = current.next_node
            if current == self.head:
                break
        return result

class CircularDoublyLinkedList(DoublyLinkedList):
    def add_at_beginning(self, value):
        new_node = Node(value)
        if self.head is None:
            self.tail = new_node
        else:
            new_node.next_node = self.head
            self.head.previous_node = new_node
        self.head = new_node
        self.head.previous_node = self.tail
        self.tail.next_node = self.head
        self._size += 1

    def add_at_end(self, value):
        new_node = Node(value)
        if self.tail is None:
            self.head = new_node
        else:
            new_node.previous_node = self.tail
            self.tail.next_node = new_node
        self.tail = new_node
        self.head.previous_node = self.tail
        self.tail.next_node = self.head
        self._size += 1

    def remove_from_beginning(self):
        if self.head is None:
            return None
        removed_value = self.head.value
        if self.head == self.tail:
            self.head = self.tail = None
        else:
            self.head = self.head.next_node
            self.head.previous_node = self.tail
            self.tail.next_node = self.head
        self._size -= 1
        return removed_value

    def remove_from_end(self):
        if self.tail is None:
            return None
        removed_value = self.tail.value
        if self.head == self.tail:
            self.head = self.tail = None
        else:
            self.tail = self.tail.previous_node
            self.tail.next_node = self.head
            self.head.previous_node = self.tail
        self._size -= 1
        return removed_value

    def remove_value(self, value):
        if self.head is None:
            return None

        current = self.head
        while True:
            if current.value == value:
                break
            current = current.next_node
            if current == self.head:
                return None

        removed_value = current.value
        if self.head == self.tail:
            self.head = self.tail = None
        else:
            current.previous_node.next_node = current.next_node
            current.next_node.previous_node = current.previous_node
            if current == self.head:
                self.head = current.next_node
            if current == self.tail:
                self.tail = current.previous_node

        self._size -= 1
        return removed_value

    def find(self, value):
        if self.head is None:
            return None
        current = self.head
        while True:
            if current.value == value:
                return current
            current = current.next_node
            if current == self.head:
                break
        return None

    def to_list(self):
        if self.head is None:
            return []
        result = []
        current = self.head
        while True:
            result.append(current.value)
            current = current.next_node
            if current == self.head:
                break
        return result

    def to_list_reverse(self):
        if self.tail is None:
            return []
        result = []
        current = self.tail
        while True:
            result.append(current.value)
            current = current.previous_node
            if current == self.tail:
                break
        return result

class QueueFIFO:
    def __init__(self):
        self._list = SinglyLinkedList()

    def enqueue(self, value):
        self._list.add_at_end(value)

    def dequeue(self):
        return self._list.remove_from_beginning()

    def count_elements(self):
        return self._list.count_elements()

    def display(self):
        self._list.display()

class StackLIFO:
    def __init__(self):
        self._list = SinglyLinkedList()

    def push(self, value):
        self._list.add_at_beginning(value)

    def pop(self):
        return self._list.remove_from_beginning()

    def count_elements(self):
        return self._list.count_elements()

    def display(self):
        self._list.display()
