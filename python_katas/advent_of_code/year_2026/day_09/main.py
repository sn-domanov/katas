from pathlib import Path

from .solver import Solver


def main():
    input_path = Path(__file__).parent / "input.txt"
    lines = input_path.read_text().splitlines()

    print(f"Part 1: {Solver(lines).solve()}")
    print(f"Part 2: {Solver(lines).solve(part2=True)}")


if __name__ == "__main__":
    main()
