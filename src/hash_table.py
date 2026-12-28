from .linked_list import LinkedList


class HashTable:
    """Hash Table dengan fungsi hash polynomial dan Separate Chaining."""

    def __init__(
        self,
        capacity: int = 8,
        max_load_factor: float = 0.75,
        auto_resize: bool = True,
    ):
        if capacity < 1:
            raise ValueError("Kapasitas Hash Table minimal 1.")

        if not 0 < max_load_factor <= 1:
            raise ValueError(
                "Load factor maksimum harus berada di antara 0 dan 1."
            )

        self.capacity = capacity
        self.max_load_factor = max_load_factor
        self.auto_resize = auto_resize

        self.buckets = [
            LinkedList() for _ in range(capacity)
        ]

        self.size = 0
        self.total_collisions = 0

    def _hash(self, key: str) -> int:
        """Mengubah string resi menjadi indeks bucket."""

        if not isinstance(key, str) or not key:
            raise ValueError(
                "Key nomor resi harus berupa teks dan tidak kosong."
            )

        result = 0

        for character in key.upper():
            result = (
                result * 31 + ord(character)
            ) % self.capacity

        return result

    def load_factor(self) -> float:
        return self.size / self.capacity

    def insert(self, key: str, value):
        """Memasukkan data baru atau memperbarui data yang sudah ada."""

        if not isinstance(key, str) or not key:
            raise ValueError(
                "Key nomor resi harus berupa teks dan tidak kosong."
            )

        index = self._hash(key)
        bucket = self.buckets[index]

        if bucket.contains(key):
            bucket.insert_or_update(key, value)
            return index

        # Collision terjadi jika bucket sudah ditempati key lain.
        if len(bucket) > 0:
            self.total_collisions += 1

        bucket.insert_or_update(key, value)
        self.size += 1

        # Resize otomatis ketika load factor melewati batas.
        if self.auto_resize and self.load_factor() > self.max_load_factor:
            self._resize(self.capacity * 2)
            return self._hash(key)

        return index

    def search(self, key):
        if not isinstance(key, str) or not key:
            return None

        index = self._hash(key)

        return self.buckets[index].search(key)

    def delete(self, key):
        if not isinstance(key, str) or not key:
            return None

        index = self._hash(key)
        removed_value = self.buckets[index].delete(key)

        if removed_value is not None:
            self.size -= 1

        return removed_value

    def _resize(self, new_capacity: int) -> None:
        """Membuat bucket baru dan memasukkan ulang semua data."""

        old_items = [
            item
            for bucket in self.buckets
            for item in bucket.items()
        ]

        self.capacity = new_capacity

        self.buckets = [
            LinkedList() for _ in range(new_capacity)
        ]

        self.size = 0
        self.total_collisions = 0

        # Rehashing: setiap key dihitung ulang indeksnya.
        for key, value in old_items:
            index = self._hash(key)
            bucket = self.buckets[index]

            if len(bucket) > 0:
                self.total_collisions += 1

            bucket.insert_or_update(key, value)
            self.size += 1

    def all_items(self):
        for bucket in self.buckets:
            yield from bucket.items()

    def stats(self) -> dict:
        return {
            "jumlah_data": self.size,
            "kapasitas": self.capacity,
            "load_factor": self.load_factor(),
            "collision": self.total_collisions,
        }