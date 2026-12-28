from collections import deque


class DeliveryQueue:
    """Antrean pengiriman menggunakan prinsip FIFO."""

    def __init__(self):
        self._items = deque()

    def enqueue(self, package) -> None:
        self._items.append(package)

    def dequeue(self):
        if not self._items:
            return None

        return self._items.popleft()

    def is_empty(self) -> bool:
        return len(self._items) == 0

    def __len__(self) -> int:
        return len(self._items)

    def contains_resi(self, nomor_resi: str) -> bool:
        return any(
            item.nomor_resi == nomor_resi
            for item in self._items
        )