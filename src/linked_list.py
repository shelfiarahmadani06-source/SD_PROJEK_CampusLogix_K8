class Node:
    """Satu simpul pada Linked List."""

    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.next = None


class LinkedList:
    """Linked List sederhana sebagai rantai pada setiap bucket Hash Table."""

    def __init__(self):
        self.head = None

    def contains(self, key) -> bool:
        current = self.head

        while current is not None:
            if current.key == key:
                return True

            current = current.next

        return False

    def search(self, key):
        current = self.head

        while current is not None:
            if current.key == key:
                return current.value

            current = current.next

        return None

    def insert_or_update(self, key, value) -> bool:
        """Tambah key baru atau perbarui value jika key sudah ada."""

        current = self.head

        while current is not None:
            if current.key == key:
                current.value = value
                return False

            current = current.next

        new_node = Node(key, value)
        new_node.next = self.head
        self.head = new_node

        return True

    def delete(self, key):
        previous = None
        current = self.head

        while current is not None:
            if current.key == key:

                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next

                return current.value

            previous = current
            current = current.next

        return None

    def items(self):
        current = self.head

        while current is not None:
            yield current.key, current.value
            current = current.next

    def __len__(self) -> int:
        count = 0
        current = self.head

        while current is not None:
            count += 1
            current = current.next

        return count