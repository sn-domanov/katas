import heapq
import math

Point = tuple[int, int]

OFFSETS = [(0, 1), (0, -1), (1, 0), (-1, 0)]

# 0 = walkable, 1 = obstacle
grid = [
    [0, 0, 0, 0, 0],
    [0, 1, 1, 0, 0],
    [0, 0, 0, 0, 0],
    [0, 0, 1, 1, 0],
    [0, 0, 0, 0, 0],
]


def dijkstra(grid: list[list[int]], source: Point, target: Point | None = None):
    R, C = len(grid), len(grid[0])

    previous: dict[Point, Point | None] = {}
    distances = {
        (r, c): math.inf for r in range(R) for c in range(C) if grid[r][c] == 0
    }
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

        for dr, dc in OFFSETS:
            neighbor: Point = (node[0] + dr, node[1] + dc)
            if neighbor not in distances:
                continue

            new_distance = distance + 1
            if new_distance < distances[neighbor]:
                previous[neighbor] = node
                distances[neighbor] = new_distance
                heapq.heappush(queue, (new_distance, neighbor))

    # Return distances from source and previous nodes for each node
    # to rebuild path separately
    if target is None:
        return distances, previous

    # Or rebuild path in the same function
    path: list[Point] = []
    node = target

    while node is not None:
        path.append(node)
        node = previous.get(node)

    return distances[target], reversed(path)


def main() -> None:
    source: Point = (0, 0)
    target: Point = (4, 4)

    distances, _ = dijkstra(grid, source)
    print(f"From {source}: {distances}", end="\n\n")

    distance, path = dijkstra(grid, source, target)
    print(
        f"From {source} to {target}: {distance} via {' -> '.join([str(point) for point in path])}"
    )


if __name__ == "__main__":
    main()
