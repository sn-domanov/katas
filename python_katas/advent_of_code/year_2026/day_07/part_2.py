from collections import defaultdict
from collections.abc import Iterable, Iterator
from dataclasses import dataclass
from pathlib import Path

from z3 import Real, Solver, sat, unsat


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


def parse_instructions(lines: Iterable[str]) -> dict[str, list[Instruction]]:
    instructions = defaultdict(list)

    for line in lines:
        inst = line.strip().split()

        if "at" in inst:
            x, y = map(int, inst[-1].split(","))
            instructions[inst[0]].append(Point(x, y))
        elif "between" in inst:
            instructions[inst[0]].append(Midpoint(inst[-3], inst[-1]))
        elif "from" in inst:
            dx, dy = map(int, inst[2].split(","))
            origin = inst[-1]
            instructions[inst[0]].append(Vector(dx, dy, origin))
        else:
            raise ValueError(f"Cannot parse instruction: {line}")

    return instructions


def solve(instructions: dict[str, list[Instruction]], node_name: str) -> Point:
    s = Solver()
    points = {}

    def get_point(name: str):
        if name not in points:
            points[name] = (
                Real(f"{name}_x"),
                Real(f"{name}_y"),
            )

        return points[name]

    for name, insts in instructions.items():
        x, y = get_point(name)

        for inst in insts:
            if isinstance(inst, Point):
                s.add(x == inst.x)
                s.add(y == inst.y)

            elif isinstance(inst, Vector):
                ox, oy = get_point(inst.origin)

                s.add(x == ox + inst.dx)
                s.add(y == oy + inst.dy)

            elif isinstance(inst, Midpoint):
                ax, ay = get_point(inst.endpoint_a)
                bx, by = get_point(inst.endpoint_b)

                # Avoid division
                s.add(2 * x == ax + bx)
                s.add(2 * y == ay + by)
            else:
                raise ValueError(f"Unknown instruction type: {type(inst)}")

    result = s.check()

    if result == unsat:
        raise ValueError("The instruction system is inconsistent")

    if result != sat:
        raise RuntimeError(f"Solver returned: {result}")

    model = s.model()
    x, y = get_point(node_name)

    result_x = model.eval(x).as_long()  # pyright: ignore[reportAttributeAccessIssue]
    result_y = model.eval(y).as_long()  # pyright: ignore[reportAttributeAccessIssue]

    return Point(result_x, result_y)


def main() -> None:
    input_path = Path(__file__).parent / "input.txt"

    instructions = parse_instructions(read_input(input_path))

    node = solve(instructions, "X")

    print(f"X is at {node.x},{node.y}.")


if __name__ == "__main__":
    main()
