from collections.abc import Callable, Iterable, Iterator
from dataclasses import dataclass
from pathlib import Path


@dataclass(slots=True)
class Point:
    x: int
    y: int


@dataclass(slots=True)
class Vector:
    dx: int
    dy: int
    origin: str


@dataclass(slots=True)
class Midpoint:
    endpoint_a: str
    endpoint_b: str


Instruction = Point | Vector | Midpoint


def read_input(path: Path) -> Iterator[str]:
    with path.open() as file:
        yield from file


def parse_instructions(lines: Iterable[str]) -> dict[str, Instruction]:
    instructions = {}

    for line in lines:
        inst = line.strip().split()

        if "at" in inst:
            x, y = map(int, inst[-1].split(","))
            instructions[inst[0]] = Point(x, y)
        elif "between" in inst:
            instructions[inst[0]] = Midpoint(inst[-3], inst[-1])
        elif "from" in inst:
            dx, dy = map(int, inst[2].split(","))
            origin = inst[-1]
            instructions[inst[0]] = Vector(dx, dy, origin)
        else:
            raise ValueError(f"Cannot parse instruction: {line}")

    return instructions


def build_finder(instructions: dict[str, Instruction]) -> Callable[[str], Point]:
    def find(node_name: str) -> Point:
        inst = instructions[node_name]

        if isinstance(inst, Point):
            return inst

        elif isinstance(inst, Vector):
            origin = find(inst.origin)
            return Point(origin.x + inst.dx, origin.y + inst.dy)

        elif isinstance(inst, Midpoint):
            a = find(inst.endpoint_a)
            b = find(inst.endpoint_b)
            return Point((a.x + b.x) // 2, (a.y + b.y) // 2)

        else:
            raise ValueError(f"Unknown instruction type: {type(inst)}")

    return find


def main() -> None:
    input_path = Path(__file__).parent / "input.txt"

    instructions = parse_instructions(read_input(input_path))

    finder = build_finder(instructions)
    node = finder("SHOVEL")

    print(f"Shovel is at {node.x},{node.y}.")


if __name__ == "__main__":
    main()
