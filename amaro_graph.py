# AMARO Graph - BFS and DFS
from collections import deque

# Undirected graph; neighbors are listed alphabetically.
graph = {
    "A": ["M", "R"],
    "M": ["A", "O", "R"],
    "R": ["A", "M", "O"],
    "O": ["M", "R"],
}

def bfs(graph, start):
    """Breadth-First Search: visit vertices level by level."""
    visited = {start}
    queue = deque([start])
    order = []
    while queue:
        vertex = queue.popleft()
        order.append(vertex)
        for neighbor in graph[vertex]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return order

def dfs(graph, start, visited=None, order=None):
    """Depth-First Search using recursion."""
    if visited is None:
        visited = set()
    if order is None:
        order = []
    visited.add(start)
    order.append(start)
    for neighbor in graph[start]:
        if neighbor not in visited:
            dfs(graph, neighbor, visited, order)
    return order

if __name__ == "__main__":
    print("AMARO GRAPH")
    print("BFS:", " -> ".join(bfs(graph, "A")))
    print("DFS:", " -> ".join(dfs(graph, "A")))
