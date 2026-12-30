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


def manhattan(a: Point, b: Point):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def astar(grid: list[list[int]], source: Point, target: Point):
    R, C = len(grid), len(grid[0])

    previous: dict[Point, Point | None] = {}
    distances = {
        (r, c): math.inf for r in range(R) for c in range(C) if grid[r][c] == 0
    }

    distances[source] = 0

    # Priority queue: f_score, g_score, node
    queue = [(0 + manhattan(source, target), 0, source)]

    while queue:
        _, distance, node = heapq.heappop(queue)

        # Ignore stale queue entries
        if distance > distances[node]:
            continue

        if node == target:
            break

        for dr, dc in OFFSETS:
            neighbor = (node[0] + dr, node[1] + dc)
            if neighbor not in distances:
                continue

            new_distance = distance + 1

            if new_distance < distances[neighbor]:
                previous[neighbor] = node
                distances[neighbor] = new_distance

                priority = new_distance + manhattan(neighbor, target)

                heapq.heappush(
                    queue,
                    (priority, new_distance, neighbor),
                )

    # Rebuild path in the same function
    path: list[Point] = []
    node = target

    while node is not None:
        path.append(node)
        node = previous.get(node)

    return distances[target], reversed(path)


def main() -> None:
    source: Point = (0, 0)
    target: Point = (4, 4)
    
    distance, path = astar(grid, source, target)
    print(
        f"From {source} to {target}: {distance} via {' -> '.join([str(point) for point in path])}"
    )


if __name__ == "__main__":
    main()
