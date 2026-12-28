import unittest
from pathlib import Path

from src.bfs import bfs
from src.dfs import dfs
from src.graph import START_VERTEX, load_graph_from_json
from src.hash_table import HashTable
from src.linked_list import LinkedList
from src.main import GRAPH_JSON, load_packages
from src.package import Paket
from src.queue import DeliveryQueue


class TestPackage(unittest.TestCase):

    def test_membuat_paket(self):
        paket = Paket(
            "pkg-2026-0001",
            "Ahmad",
            "Siti",
            "Kantor Rektorat",
            2.5
        )

        self.assertEqual(paket.nomor_resi, "PKG-2026-0001")
        self.assertEqual(paket.berat, 2.5)
        self.assertEqual(paket.status, "Dalam proses")
        self.assertIn("PKG-2026-0001", str(paket))

    def test_berat_tidak_valid(self):
        with self.assertRaises(ValueError):
            Paket("PKG-1", "A", "B", "Kantor Rektorat", 0)


class TestLinkedList(unittest.TestCase):

    def test_insert_search_update_delete(self):
        linked = LinkedList()

        self.assertTrue(
            linked.insert_or_update("A", 10)
        )

        self.assertEqual(linked.search("A"), 10)

        self.assertFalse(
            linked.insert_or_update("A", 20)
        )

        self.assertEqual(linked.search("A"), 20)
        self.assertEqual(linked.delete("A"), 20)
        self.assertIsNone(linked.search("A"))


class TestHashTable(unittest.TestCase):

    def test_insert_search_delete(self):
        table = HashTable(capacity=4)

        table.insert("PKG-1", "data")

        self.assertEqual(
            table.search("PKG-1"),
            "data"
        )

        self.assertEqual(
            table.delete("PKG-1"),
            "data"
        )

        self.assertIsNone(
            table.search("PKG-1")
        )

    def test_collision_dan_update(self):
        table = HashTable(
            capacity=2,
            max_load_factor=1.0
        )

        table.insert("A", 1)
        table.insert("C", 2)

        self.assertEqual(table.size, 2)
        self.assertGreaterEqual(table.total_collisions, 1)

        table.insert("A", 99)

        self.assertEqual(table.size, 2)
        self.assertEqual(table.search("A"), 99)

    def test_resize_dapat_dinonaktifkan_untuk_pembanding_benchmark(self):
        table = HashTable(
            capacity=8,
            max_load_factor=0.75,
            auto_resize=False
        )
        for number in range(10):
            table.insert(f"PKG-{number:04d}", number)
        self.assertEqual(table.capacity, 8)
        self.assertEqual(table.size, 10)
        self.assertGreater(table.load_factor(), 0.75)

    def test_resize_rehash_semua_data(self):
        table = HashTable(
            capacity=4,
            max_load_factor=0.75
        )

        for number in range(40):
            table.insert(f"PKG-{number:04d}", number)

        self.assertGreater(table.capacity, 4)
        self.assertEqual(table.size, 40)

        for number in range(40):
            self.assertEqual(
                table.search(f"PKG-{number:04d}"),
                number
            )


class TestGraphTraversal(unittest.TestCase):

    def setUp(self):
        self.graph = load_graph_from_json(GRAPH_JSON)

    def test_jumlah_vertex_dan_edge(self):
        self.assertEqual(len(self.graph.vertices()), 15)
        self.assertEqual(len(self.graph.edges()), 20)

    def test_bfs(self):
        result = bfs(
            self.graph,
            "Pos Logistik Kampus",
            "Masjid"
        )

        self.assertIsNotNone(result)
        self.assertEqual(result["route"][0], "Pos Logistik Kampus")
        self.assertEqual(result["route"][-1], "Masjid")

        self.assertEqual(
            result["transits"],
            len(result["route"]) - 1
        )

    def test_dfs(self):
        result = dfs(self.graph, "Pos Logistik Kampus")

        self.assertEqual(len(result), 15)
        self.assertEqual(len(set(result)), 15)

    def test_vertex_tidak_ditemukan(self):
        self.assertIsNone(
            bfs(self.graph, "Tidak Ada", "Kantor Rektorat")
        )

        self.assertEqual(
            dfs(self.graph, "Tidak Ada"),
            []
        )


class TestQueueAndIntegration(unittest.TestCase):

    def test_queue_fifo(self):
        queue = DeliveryQueue()

        queue.enqueue("Paket 1")
        queue.enqueue("Paket 2")

        self.assertEqual(queue.dequeue(), "Paket 1")
        self.assertEqual(queue.dequeue(), "Paket 2")
        self.assertIsNone(queue.dequeue())

    def test_integrasi_csv_hash_dan_bfs(self):
        table = HashTable()

        csv_path = (
            Path(__file__).resolve().parents[1]
            / "data"
            / "packages.csv"
        )

        total = load_packages(table, csv_path)

        self.assertEqual(total, 150)
        self.assertEqual(table.size, total)

        package = table.search("PKG-2026-0001")

        self.assertIsNotNone(package)

        graph = load_graph_from_json(GRAPH_JSON)

        route = bfs(
            graph,
            START_VERTEX,
            package.gedung_tujuan
        )

        self.assertIsNotNone(route)

        # Pastikan seluruh tujuan pada dataset tersedia dalam graf.
        for _, loaded_package in table.all_items():
            self.assertIn(loaded_package.gedung_tujuan, graph.adjacency)
            self.assertNotEqual(loaded_package.gedung_tujuan, START_VERTEX)


if __name__ == "__main__":
    unittest.main()