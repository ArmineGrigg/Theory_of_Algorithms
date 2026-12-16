
import heapq

def dijkstra(graph, start):
    distances = {v: float("inf") for v in graph}
    distances[start] = 0

    queue = [(0, start)]

    while queue:
        current_distance, vertex = heapq.heappop(queue)

        if current_distance > distances[vertex]:
            continue

        for neighbor, weight in graph[vertex]:
            distance = current_distance + weight

            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(queue, (distance, neighbor))

    return distances


graph = {
    "A": [("B", 4), ("C", 1)],
    "B": [("A", 4), ("D", 2)],
    "C": [("A", 1), ("D", 5)],
    "D": [("B", 2), ("C", 5)]
}

result = dijkstra(graph, "A")

for vertex, distance in result.items():
    print(vertex, ":", distance)
