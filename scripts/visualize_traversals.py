from pathlib import Path
import sys
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.graph import START_VERTEX, load_graph_from_json
from src.bfs import bfs_traversal
from src.dfs import dfs_traversal
from visualize_graph import POSITIONS, VERTEX_ORDER, draw_building


def draw_traversal_map(graph, output_path, algorithm, result, color):
    """Menggambar traversal pada denah arsitektur CampusLogix yang sama dengan peta utama."""
    vertices = graph.vertices()
    edges = graph.edges()

    if len(vertices) != 15 or len(edges) != 20:
        raise ValueError(
            f"Graf harus berisi 15 vertex dan 20 edge; "
            f"ditemukan {len(vertices)} vertex dan {len(edges)} edge."
        )
    if set(vertices) != set(POSITIONS):
        raise ValueError("Nama vertex tidak cocok dengan posisi pada denah CampusLogix.")

    order = result["order"]
    tree_edges = {frozenset(edge) for edge in result["tree_edges"]}
    visit_number = {name: i + 1 for i, name in enumerate(order)}

    fig = plt.figure(figsize=(23, 15), dpi=180, facecolor="#F4F7F2")
    ax = fig.add_axes([.035, .09, .69, .82])
    ax.set_facecolor("#E8F1E5")

    # Seluruh 20 edge tetap ditampilkan sebagai jaringan dasar.
    # Edge pohon traversal ditonjolkan dengan warna algoritma.
    for a, b, distance in edges:
        x1, y1 = POSITIONS[a]
        x2, y2 = POSITIONS[b]
        key = frozenset((a, b))
        selected = key in tree_edges

        if selected:
            ax.plot([x1, x2], [y1, y2], color=color, lw=16,
                    solid_capstyle="round", alpha=.28, zorder=2)
            ax.plot([x1, x2], [y1, y2], color=color, lw=5.2,
                    solid_capstyle="round", zorder=3)
        else:
            ax.plot([x1, x2], [y1, y2], color="#B8C1C0", lw=9,
                    solid_capstyle="round", alpha=.55, zorder=1)
            ax.plot([x1, x2], [y1, y2], color="#FFFDF5", lw=5.5,
                    solid_capstyle="round", zorder=2)

        # Label jarak untuk semua edge, termasuk edge yang tidak menjadi edge pohon.
        dx, dy = x2 - x1, y2 - y1
        length = max((dx * dx + dy * dy) ** .5, .001)
        side = 1 if (len(a) + len(b)) % 2 == 0 else -1
        offset = .30 * side
        mx = (x1 + x2) / 2 - (dy / length) * offset
        my = (y1 + y2) / 2 + (dx / length) * offset
        ax.text(
            mx, my, f"{distance} m",
            ha="center", va="center", fontsize=9.5,
            fontweight="bold", color="#263D4B", zorder=8,
            bbox=dict(boxstyle="round,pad=.28", fc="white",
                      ec=color if selected else "#B8C3C7",
                      lw=1.4 if selected else 1.0)
        )

    # Bentuk gedung menggunakan ilustrasi arsitektur spesifik tiap lokasi.
    # Nomor pada pin adalah urutan kunjungan BFS/DFS, bukan nomor vertex statis.
    for name in VERTEX_ORDER:
        if name not in visit_number:
            continue
        x, y = POSITIONS[name]
        draw_building(ax, x, y, name, visit_number[name])

    ax.set_xlim(-.3, 15.5)
    ax.set_ylim(-1.5, 11.5)
    ax.set_aspect("equal")
    ax.axis("off")

    # Panel kanan: urutan kunjungan yang mudah dibaca.
    panel = fig.add_axes([.755, .12, .225, .76])
    panel.axis("off")
    panel.add_patch(FancyBboxPatch(
        (0, 0), 1, 1, transform=panel.transAxes,
        boxstyle="round,pad=.012,rounding_size=.025",
        fc="white", ec="#C8D5D8", lw=1.5
    ))
    panel.text(.08, .955, f"URUTAN KUNJUNGAN {algorithm}",
               transform=panel.transAxes, fontsize=15,
               fontweight="bold", color=color, va="top")
    panel.text(.08, .905, f"Titik awal: {START_VERTEX}",
               transform=panel.transAxes, fontsize=9.5,
               color="#52656D", va="top")

    y = .835
    step = .052
    for idx, name in enumerate(order, start=1):
        panel.text(
            .09, y, f"{idx:02d}", transform=panel.transAxes,
            fontsize=9, fontweight="bold", color="white",
            va="center", ha="center",
            bbox=dict(boxstyle="circle,pad=.30", fc=color, ec="none")
        )
        panel.text(
            .19, y, name, transform=panel.transAxes,
            fontsize=9.2, color="#203747", va="center"
        )
        y -= step

    panel.text(.08, .035, "Garis berwarna = edge penemuan traversal\n"
               "Garis abu-abu = edge graf lainnya",
               transform=panel.transAxes, fontsize=8.5,
               color="#52656D", va="bottom", linespacing=1.4)

    fig.suptitle(
        f"CAMPUSLOGIX\nDENAH PENELUSURAN {algorithm}",
        y=.985, fontsize=24, fontweight="bold",
        color="#173F5F", linespacing=1.15
    )
    fig.text(
        .50, .895,
        f"15 vertex • 20 edge • {len(order)} lokasi dikunjungi • "
        f"Titik awal: {START_VERTEX}",
        ha="center", fontsize=11, color="#52656D"
    )
    fig.text(
        .04, .035,
        "Bentuk gedung mengikuti ilustrasi arsitektur pada denah utama. "
        "Posisi bersifat skematis; bobot jarak mengikuti campus_graph.json.",
        fontsize=9, color="#52656D"
    )

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output_path, dpi=300, bbox_inches="tight",
                facecolor=fig.get_facecolor())
    plt.close(fig)
    print(f"Visualisasi {algorithm} tersimpan: {output_path}")


def tampilkan_hasil(nama, hasil):
    print("\\n" + "=" * 55)
    print(f"HASIL GRAPH TRAVERSAL {nama}")
    print("=" * 55)
    print(f"Titik awal: {START_VERTEX}")
    print("\\nUrutan kunjungan vertex:")
    for nomor, vertex in enumerate(hasil["order"], start=1):
        print(f"{nomor:2}. {vertex}")
    print("\\nUrutan lengkap:")
    print(" -> ".join(hasil["order"]))
    print("\\nJumlah vertex dikunjungi:", len(hasil["order"]))
    print("\\nEdge penemuan:")
    for asal, tujuan in hasil["tree_edges"]:
        print(f"{asal} -> {tujuan}")


def main():
    graph = load_graph_from_json(ROOT / "data" / "campus_graph.json")

    print("\\n==========================================")
    print("CAMPUSLOGIX - GRAPH TRAVERSAL")
    print("==========================================")
    print("Jumlah Vertex:", len(graph.vertices()))
    print("Jumlah Edge:", len(graph.edges()))

    hasil_bfs = bfs_traversal(graph, START_VERTEX)
    hasil_dfs = dfs_traversal(graph, START_VERTEX)

    tampilkan_hasil("BFS", hasil_bfs)
    tampilkan_hasil("DFS", hasil_dfs)

    draw_traversal_map(
        graph,
        ROOT / "results" / "visualisasi_bfs.png",
        "BFS",
        hasil_bfs,
        "#168B75",
    )
    draw_traversal_map(
        graph,
        ROOT / "results" / "visualisasi_dfs.png",
        "DFS",
        hasil_dfs,
        "#C47A21",
    )

    print("\\n" + "=" * 55)
    print("PERBANDINGAN BFS DAN DFS")
    print("=" * 55)
    print("Jumlah vertex BFS:", len(hasil_bfs["order"]))
    print("Jumlah vertex DFS:", len(hasil_dfs["order"]))
    print("Kompleksitas waktu BFS: O(V + E)")
    print("Kompleksitas waktu DFS: O(V + E)")
    print("Kompleksitas memori BFS: O(V)")
    print("Kompleksitas memori DFS: O(V)")
    print("\\nPengujian Graph Traversal selesai.")


if __name__ == "__main__":
    main()
