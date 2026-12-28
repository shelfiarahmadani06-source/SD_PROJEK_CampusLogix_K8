def dfs_traversal(graph, start):
    """Menelusuri semua vertex dengan Depth-First Search."""

    if start not in graph.adjacency:
        return {"order": [], "tree_edges": []}

    visited = set()
    order = []
    tree_edges = []

    def explore(current):
        visited.add(current)
        order.append(current)

        for neighbor in graph.neighbors(current):
            if neighbor not in visited:
                tree_edges.append((current, neighbor))
                explore(neighbor)

    explore(start)

    return {
        "order": order,
        "tree_edges": tree_edges
    }


def dfs(graph, start):
    """Mengembalikan urutan kunjungan DFS."""

    result = dfs_traversal(graph, start)
    return result["order"]