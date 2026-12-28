import json
from pathlib import Path


START_VERTEX = "Pos Logistik Kampus"


class CampusGraph:
    """Graf tak berarah berbobot menggunakan Adjacency List."""

    def __init__(self):
        self.adjacency = {}

    def add_vertex(self, vertex: str) -> None:
        if not isinstance(vertex, str) or not vertex.strip():
            raise ValueError("Nama vertex tidak boleh kosong.")

        self.adjacency.setdefault(vertex, {})

    def add_edge(self, asal: str, tujuan: str, jarak: float) -> None:
        if not isinstance(jarak, (int, float)) or jarak < 0:
            raise ValueError(
                "Jarak edge harus berupa angka non-negatif."
            )

        self.add_vertex(asal)
        self.add_vertex(tujuan)

        self.adjacency[asal][tujuan] = jarak
        self.adjacency[tujuan][asal] = jarak

    def vertices(self) -> list:
        return list(self.adjacency.keys())

    def neighbors(self, vertex: str) -> dict:
        return self.adjacency.get(vertex, {})

    def edges(self) -> list:
        """Mengembalikan setiap edge tak berarah satu kali."""

        result = []
        seen = set()

        for asal, neighbors in self.adjacency.items():
            for tujuan, jarak in neighbors.items():

                pasangan = frozenset((asal, tujuan))

                if pasangan not in seen:
                    seen.add(pasangan)
                    result.append((asal, tujuan, jarak))

        return result


def load_graph_from_json(json_path: Path) -> CampusGraph:
    """Membaca data graf dari file JSON."""

    path = Path(json_path)

    with path.open("r", encoding="utf-8") as file:
        data = json.load(file)

    graph = CampusGraph()

    for edge in data.get("edges", []):

        if len(edge) != 3:
            raise ValueError(f"Format edge tidak valid: {edge}")

        graph.add_edge(
            edge[0],
            edge[1],
            edge[2]
        )

    return graph