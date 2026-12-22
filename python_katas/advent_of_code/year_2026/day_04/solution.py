from pathlib import Path


class Solution:
    def count_shortest_pattern_length(self, barcode) -> int:
        pattern_length = 1

        while pattern_length <= len(barcode):
            pattern: list[str | None] = [None] * pattern_length
            is_valid = True

            for idx, char in enumerate(barcode):
                # "?" can be any char
                if char == "?":
                    continue

                # Different chars at the same pattern position make pattern invalid
                position = idx % pattern_length

                if pattern[position] is None:
                    pattern[position] = char
                elif pattern[position] != char:
                    is_valid = False
                    break

            # The shortest pattern is valid
            if is_valid:
                return pattern_length

            pattern_length += 1

        return pattern_length


def main() -> None:
    input_path = Path(__file__).parent / "input.txt"

    with input_path.open() as file:
        # Part 1 solution
        # total_instructions = sum(
        #     [
        #         Solution().count_shortest_pattern_length(line.strip())
        #         for line in file
        #     ]
        # )

        # Part 2 change
        barcode = "".join(line.strip() for line in file)

        total_instructions = Solution().count_shortest_pattern_length(
            barcode
        )

    print(f"The total of instructions is {total_instructions}")


if __name__ == "__main__":
    main()
