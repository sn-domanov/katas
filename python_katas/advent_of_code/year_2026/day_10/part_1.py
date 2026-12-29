import math
from collections import deque
from pathlib import Path

OFFSETS = {
    (-1, 0),
    (0, 1),
    (1, 0),
    (0, -1),
}

# paths (.), crystals (#), robots (@), shelters (S)
Point = tuple[int, int]


def solve_region(region: str) -> int:
    # Parse region
    grid: dict[Point, str] = {}
    robots: list[Point] = []
    shelters: list[Point] = []

    for row, line in enumerate(region.splitlines()):
        for col, char in enumerate(line):
            if char == "@":
                robots.append((row, col))
            elif char == "S":
                shelters.append((row, col))

            grid[(row, col)] = char

    # Find distances from each point to shelter
    distances: dict[Point, int] = {p: 0 for p in shelters}
    queue = deque(shelters)

    while queue:
        point = queue.popleft()
        neighbors: list[Point] = [
            (point[0] + dr, point[1] + dc)
            for dr, dc in OFFSETS
            if grid.get((point[0] + dr, point[1] + dc)) in (".", "@")
        ]

        for neighbor in neighbors:
            if neighbor not in distances:
                distances[neighbor] = distances[point] + 1
                queue.append(neighbor)

    return sum(distances[p] for p in robots)


def main() -> None:
    input_path = Path(__file__).parent / "input.txt"

    map = input_path.read_text().strip().split("\n\n")

    part_1 = math.prod([solve_region(region) for region in map])

    print("Part 1:", part_1)


if __name__ == "__main__":
    main()