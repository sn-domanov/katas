import math
from collections.abc import Iterable
from pathlib import Path


def parse_parameters(lines: Iterable[str]) -> tuple[str, int, int]:
    params: dict[str, str] = {}

    for line in lines:
        if not line.strip():
            continue

        key, value = line.split(":", 1)
        params[key.strip()] = value.strip()

    return (
        params["Seed"],
        int(params["Password start"]),
        int(params["Password length"]),
    )


def generate_password(seed: str, start: int, length: int) -> str:
    start_idx = start - 1  # Convert from 1-based to 0-based indexing

    # Part 2
    start_idx += 100000000000000
    password = []

    for idx in range(start_idx, start_idx + length):
        # Walk idx in generated triangular numbers back into an index in seed
        while idx >= len(seed):
            # Working with generated triangular numbers
            gen_idx = idx - len(seed)

            # Previous triangular number t(t + 1)/2 <= gen_idx
            block_number = (math.isqrt(8 * gen_idx + 1) - 1) // 2

            # T[t] = t(t + 1) / 2
            block_start = block_number * (block_number + 1) // 2

            offset_in_block = gen_idx - block_start

            # Block is string[t : 2 * t + 1][::-1] -> idx = 2 * t - offset
            idx = 2 * block_number - offset_in_block

        password.append(seed[idx])

    return "".join(password)


def main() -> None:
    input_path = Path(__file__).parent / "input.txt"

    with input_path.open() as file:
        seed, start, length = parse_parameters(file)

    password = generate_password(seed, start, length)

    print(f"Password is {password}")


if __name__ == "__main__":
    main()
