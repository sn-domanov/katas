from collections import defaultdict, deque
from collections.abc import Iterable, Iterator
from math import isqrt
from pathlib import Path


def read_input(path: Path) -> Iterator[str]:
    with path.open() as file:
        yield from file


def build_grid(lines: Iterable[str]) -> dict[str, list[str]]:
    grid = defaultdict(list)

    for line in lines:
        light, neighbors = line.strip().split("-")

        for neighbor in neighbors.split(","):
            grid[light].append(neighbor)
            grid[neighbor].append(light)

    return grid


def bfs_distances(graph: dict[str, list[str]], start: str) -> dict[str, int]:
    distances = {start: 0}
    queue = deque([start])

    while queue:
        current = queue.popleft()

        for neighbor in graph[current]:
            if neighbor in distances:
                continue

            distances[neighbor] = distances[current] + 1
            queue.append(neighbor)

    return distances


def offset(a, b):
    return b[0] - a[0], b[1] - a[1]


def solution(grid: dict[str, list[str]]) -> None:
    n = isqrt(len(grid))

    corners = [light for light, neighbors in grid.items() if len(neighbors) == 2]

    # Arbitrary corner, (0, 0)
    origin = corners[0]
    dist_from_origin = bfs_distances(grid, origin)

    # Arbitrary orthogonal corner, (0, n - 1)
    second_corner = [c for c in corners if dist_from_origin[c] == n - 1][0]
    dist_from_second = bfs_distances(grid, second_corner)

    coords: dict[str, tuple[int, int]] = {}

    for light in grid:
        row = (dist_from_origin[light] + dist_from_second[light] - (n - 1)) // 2
        col = dist_from_origin[light] - row

        coords[light] = (row, col)

        # Part 1
        if row == n // 2 and col == n // 2:
            print(f"Center of the grid is light {light}")

    # Part 2
    targets = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}

    transformations = [
        lambda r, c: (r, c),
        lambda r, c: (-r, c),
        lambda r, c: (r, -c),
        lambda r, c: (-r, -c),
        lambda r, c: (c, r),
        lambda r, c: (-c, r),
        lambda r, c: (c, -r),
        lambda r, c: (-c, -r),
    ]

    for t in transformations:
        p1, p2, p3 = (t(*coords[k]) for k in targets)

        if offset(p1, p2) == offset(targets["1"], targets["2"]) and offset(
            p1, p3
        ) == offset(targets["1"], targets["3"]):
            p2026 = t(*coords["2026"])

            translation = offset(p1, targets["1"])

            row = p2026[0] + translation[0]
            col = p2026[1] + translation[1]
            
            print(f"Light 2026 row, col: {row}, {col}")
            break


def main() -> None:
    input_path = Path(__file__).parent / "input.txt"

    grid = build_grid(read_input(input_path))

    solution(grid)


if __name__ == "__main__":
    main()
