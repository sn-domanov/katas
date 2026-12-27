from collections.abc import Iterable, Iterator
from pathlib import Path

from .operation import Operation


def read_input(path: Path) -> Iterator[str]:
    with path.open() as file:
        yield from file


def parse_operations(lines: Iterable[str]) -> list[Operation]:
    return [Operation.parse(line) for line in lines]


def part_1(operations: list[Operation]) -> int:
    acc = 2026

    for operation in operations:
        acc = operation.execute(acc)

    return acc


def part_2(operations: list[Operation]) -> int:
    result = [(2026, 2026)]

    for operation in reversed(operations):
        result = operation.reverse(result)

    return sum(high - low + 1 for low, high in result)


def main() -> None:
    input_path = Path(__file__).parent / "input.txt"

    operations = parse_operations(read_input(input_path))

    print("Part 1:", part_1(operations))
    print("Part 2:", part_2(operations))


if __name__ == "__main__":
    main()
