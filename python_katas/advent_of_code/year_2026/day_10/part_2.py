import heapq
import math
from pathlib import Path

OFFSETS = {
    (-1, 0),
    (0, 1),
    (1, 0),
    (0, -1),
}

# paths (.), crystals (#), robots (@), shelters (S)
Point = tuple[int, int]
RobotPositions = tuple[Point, ...]


def solve_region(region: str) -> int:
    # Parse region
    grid: dict[Point, str] = {}
    robots: list[Point] = []
    shelters: list[Point] = []

    for row, line in enumerate(region.splitlines()):
        for col, char in enumerate(line):
            point = (row, col)

            if char == "@":
                robots.append(point)
            elif char == "S":
                shelters.append(point)

            grid[point] = char

    # Find distances from each shelter
    shelter_distances: list[dict[Point, int]] = []

    for shelter in shelters:
        distances = {shelter: 0}
        queue = [shelter]

        while queue:
            point = queue.pop(0)

            for dr, dc in OFFSETS:
                neighbor = (point[0] + dr, point[1] + dc)

                if grid.get(neighbor) not in (".", "@", "S"):
                    continue

                if neighbor not in distances:
                    distances[neighbor] = distances[point] + 1
                    queue.append(neighbor)

        shelter_distances.append(distances)

    # Initial and goal positions
    start: RobotPositions = tuple(robots)
    goal: RobotPositions = tuple(shelters)

    # A* heuristic: distance of the slowest robot
    def heuristic(positions: RobotPositions) -> int:
        return max(
            shelter_distances[i][position] for i, position in enumerate(positions)
        )

    instructions: dict[RobotPositions, int] = {start: 0}
    queue = [(heuristic(start), 0, start)]

    while queue:
        _, distance, positions = heapq.heappop(queue)

        if distance != instructions[positions]:
            continue

        if positions == goal:
            return distance

        for dr, dc in OFFSETS:
            next_positions: list[Point] = []

            for r, c in positions:
                neighbor = (r + dr, c + dc)

                if grid.get(neighbor) in (".", "@", "S"):
                    next_positions.append(neighbor)
                else:
                    next_positions.append((r, c))

            next_positions_: RobotPositions = tuple(next_positions)

            if next_positions_ == positions:
                continue

            next_cost = distance + 1

            if next_cost >= instructions.get(next_positions_, math.inf):
                continue

            instructions[next_positions_] = next_cost

            priority = next_cost + heuristic(next_positions_)

            heapq.heappush(
                queue,
                (priority, next_cost, next_positions_),
            )

    raise ValueError("No solution found")


def main() -> None:
    input_path = Path(__file__).parent / "input.txt"

    regions = input_path.read_text().strip().split("\n\n")

    results = [solve_region(region) for region in regions]

    part_2 = math.prod(results)

    print("Part 2:", part_2)


if __name__ == "__main__":
    main()
