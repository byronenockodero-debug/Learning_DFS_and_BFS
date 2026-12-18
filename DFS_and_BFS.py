from collections import deque

def bfs(graph, start):
    visited = {start}
    queue = deque([start])
    order = []
    while queue:
        v = queue.popleft()
        order.append(v)
        for u in graph[v]:
            if u not in visited:
                visited.add(u)
                queue.append(u)
    return order

def dfs(graph, start, visited=None, order=None):
    if visited is None:
        visited, order = set(), []
    visited.add(start)
    order.append(start)
    for u in graph[start]:
        if u not in visited:
            dfs(graph, u, visited, order)
    return order

if __name__ == "__main__":
    graph = {
        'A': ['B', 'C'],
        'B': ['A', 'D', 'E'],
        'C': ['A', 'F'],
        'D': ['B'],
        'E': ['B', 'F'],
        'F': ['C', 'E'],
    }
    print("BFS:", bfs(graph, 'A'))
    print("DFS:", dfs(graph, 'A'))