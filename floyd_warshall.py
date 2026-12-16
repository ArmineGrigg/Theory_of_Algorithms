
def floyd_warshall(graph):
    n = len(graph)

    dist = [row[:] for row in graph]

    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k] != float("inf") and dist[k][j] != float("inf"):
                    dist[i][j] = min(
                        dist[i][j],
                        dist[i][k] + dist[k][j]
                    )

    for i in range(n):
        if dist[i][i] < 0:
            return "Negative cycle exists"

    return dist


graph = [
    [0, 3, 10],
    [float("inf"), 0, 2],
    [float("inf"), float("inf"), 0]
]

result = floyd_warshall(graph)

if isinstance(result, str):
    print(result)
else:
    print("Shortest distance matrix:")

    for row in result:
        print(row)
