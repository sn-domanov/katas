from pathlib import Path


class Solution:
    def count_aligned_squares(self, grid: list[str]) -> int:
        trees = {
            (x, y)
            for y, row in enumerate(grid)
            for x, char in enumerate(row)
            if char == "#"
        }

        squares = set()

        for a in trees:
            for b in trees:
                # Left to right, horizontal
                if a[0] >= b[0] or a[1] != b[1]:
                    continue

                side = b[0] - a[0]
                
                c = (b[0], b[1] + side)
                d = (a[0], a[1] + side)

                if c in trees and d in trees:
                    squares.add(frozenset((a, b, c, d)))

        return len(squares)

    def count_rotated_squares(self, grid: list[str]) -> int:
        trees = {
            (x, y)
            for y, row in enumerate(grid)
            for x, char in enumerate(row)
            if char == "#"
        }

        squares = set()

        for a in trees:
            for b in trees:
                if a == b:
                    continue

                # Vector ab
                dx = b[0] - a[0]
                dy = b[1] - a[1]

                # Perpendicular vector
                px = -dy
                py = dx

                c = (b[0] + px, b[1] + py)
                d = (a[0] + px, a[1] + py)

                if c in trees and d in trees:
                    squares.add(frozenset((a, b, c, d)))

        return len(squares)


def main() -> None:
    input_path = Path(__file__).parent / "input.txt"

    with input_path.open() as file:
        grid = [line.strip() for line in file]

    count_aligned = Solution().count_aligned_squares(grid)
    count_rotated = Solution().count_rotated_squares(grid)

    print(f"The forest has {count_aligned} axis aligned and {count_rotated} rotated squares")


if __name__ == "__main__":
    main()
