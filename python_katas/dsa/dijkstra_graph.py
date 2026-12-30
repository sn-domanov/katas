import heapq
import math

graph: dict[str, dict[str, int]] = {
    "A": {"B": 4, "C": 1},
    "B": {"A": 4, "C": 2, "D": 1},
    "C": {"A": 1, "B": 2, "D": 5},
    "D": {"B": 1, "C": 5, "E": 3},
    "E": {"D": 3},
    "Z": {},
}


def dijkstra(graph: dict[str, dict[str, int]], source: str, target: str | None = None):
    previous: dict[str, str] = {}
    distances = {node: math.inf for node in graph}
    distances[source] = 0

    # Priority queue: node, distance
    queue = [(0, source)]

    while queue:
        # Lowest cost first...
        distance, node = heapq.heappop(queue)

        # ... and ignore stale queue entries
        if distance > distances[node]:
            continue

        if target is not None and node == target:
            break

        for neighbor, cost in graph[node].items():
            new_distance = distance + cost

            if new_distance < distances[neighbor]:
                previous[neighbor] = node
                distances[neighbor] = new_distance
                heapq.heappush(queue, (new_distance, neighbor))

    # Return distances from source and previous nodes for each node
    # to rebuild path separately
    if target is None:
        return distances, previous

    # Or rebuild path in the same function
    path = []
    node = target

    while node is not None:
        path.append(node)
        node = previous.get(node)

    return distances[target], reversed(path)


def main() -> None:
    distances, _ = dijkstra(graph, "A")
    print(f"From A: {distances}")

    distance, path = dijkstra(graph, "A", "E")
    print(f"From A to E: {distance} via {' -> '.join(path)}")


if __name__ == "__main__":
    main()
