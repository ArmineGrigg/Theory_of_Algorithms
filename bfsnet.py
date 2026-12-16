
from collections import deque

def bfs(residual, source, sink, parent):
    visited = set()
    queue = deque([source])

    visited.add(source)

    while queue:
        u = queue.popleft()

        for v in range(len(residual)):
            if v not in visited and residual[u][v] > 0:
                visited.add(v)
                parent[v] = u
                queue.append(v)

                if v == sink:
                    return True

    return False


def edmonds_karp(graph, source, sink):
    n = len(graph)
    residual = [row[:] for row in graph]

    parent = [-1] * n
    max_flow = 0

    while bfs(residual, source, sink, parent):
        path_flow = float("inf")
        v = sink

        while v != source:
            u = parent[v]
            path_flow = min(path_flow, residual[u][v])
            v = u

        v = sink

        while v != source:
            u = parent[v]
            residual[u][v] -= path_flow
            residual[v][u] += path_flow
            v = u

        max_flow += path_flow

    return max_flow


graph = [
    [0, 10, 5, 0],
    [0, 0, 15, 10],
    [0, 0, 0, 10],
    [0, 0, 0, 0]
]

source = 0
sink = 3

print("Maximum flow:", edmonds_karp(graph, source, sink))
