from collections import deque


def bfs(graph, start, goal):
    """Mencari rute dengan jumlah transit paling sedikit."""

    if start not in graph.adjacency or goal not in graph.adjacency:
        return None

    queue = deque([start])
    parent = {start: None}

    while queue:
        current = queue.popleft()

        if current == goal:
            break

        for neighbor in graph.neighbors(current):
            if neighbor not in parent:
                parent[neighbor] = current
                queue.append(neighbor)

    if goal not in parent:
        return None

    route = []
    current = goal

    while current is not None:
        route.append(current)
        current = parent[current]

    route.reverse()

    total_distance = sum(
        graph.neighbors(route[i])[route[i + 1]]
        for i in range(len(route) - 1)
    )

    return {
        "route": route,
        "transits": len(route) - 1,
        "distance": total_distance
    }

def bfs_traversal(graph, start):
    """Menelusuri semua vertex menggunakan BFS dan mencatat edge penemuan."""

    if start not in graph.adjacency:
        return {"order": [], "tree_edges": []}

    queue = deque([start])
    visited = {start}
    order = []
    tree_edges = []

    while queue:
        current = queue.popleft()
        order.append(current)

        for neighbor in graph.neighbors(current):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
                tree_edges.append((current, neighbor))

    return {
        "order": order,
        "tree_edges": tree_edges
    }