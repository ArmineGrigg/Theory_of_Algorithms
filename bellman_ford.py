
def bellman_ford(vertices, edges, start):
    distances = {v: float("inf") for v in vertices}
    distances[start] = 0

    for _ in range(len(vertices) - 1):
        for u, v, weight in edges:
            if distances[u] != float("inf"):
                if distances[u] + weight < distances[v]:
                    distances[v] = distances[u] + weight

    for u, v, weight in edges:
        if distances[u] != float("inf"):
            if distances[u] + weight < distances[v]:
                return "Negative cycle exists"

    return distances


vertices = ["A", "B", "C", "D"]

edges = [
    ("A", "B", 4),
    ("A", "C", 5),
    ("B", "C", -2),
    ("C", "D", 3),
    ("B", "D", 4)
]

result = bellman_ford(vertices, edges, "A")

print(result)
