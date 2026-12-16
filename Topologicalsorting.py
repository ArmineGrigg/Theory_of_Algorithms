
from collections import deque

def topological_sort(graph):
    indegree = {v: 0 for v in graph}

    for v in graph:
        for neighbor in graph[v]:
            indegree[neighbor] += 1

    queue = deque()

    for v in graph:
        if indegree[v] == 0:
            queue.append(v)

    result = []

    while queue:
        vertex = queue.popleft()
        result.append(vertex)

        for neighbor in graph[vertex]:
            indegree[neighbor] -= 1

            if indegree[neighbor] == 0:
                queue.append(neighbor)

    if len(result) != len(graph):
        return "Cycle exists"

    return result


graph = {
    "A": ["C"],
    "B": ["C"],
    "C": ["D"],
    "D": []
}

print("Topological order:", topological_sort(graph))
