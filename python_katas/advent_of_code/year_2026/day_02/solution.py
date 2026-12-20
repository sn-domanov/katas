from collections import Counter


class Solution:
    pattern = "roygbv"

    def calculate_distance(self, program: str) -> int:
        pattern_length = len(self.pattern)

        waypoints = {color: idx for (idx, color) in enumerate(self.pattern)}

        current_idx = 0
        total_distance = 0

        for point in program:
            next_idx = waypoints[point]
            distance = (next_idx - current_idx) % pattern_length

            total_distance += pattern_length if distance == 0 else distance
            current_idx = next_idx

        return total_distance

    def calculate_max_distance(self, program: str) -> int:
        pattern_length = len(self.pattern)

        counter = Counter(program)

        current_idx = 0
        total_distance = 0

        while counter:
            for steps in range(pattern_length, 0, -1):
                next_idx = (current_idx + steps) % pattern_length
                next_color = self.pattern[next_idx]

                if counter[next_color]:
                    count = counter.pop(next_color)

                    total_distance += steps + pattern_length * (count - 1)

                    current_idx = next_idx
                    break

        return total_distance


def main() -> None:
    program = input("Please enter the robot's program: ")

    distance = Solution().calculate_distance(program)
    max_distance = Solution().calculate_max_distance(program)

    print(f"\nThe program would cause the robot to travel: {distance}")
    print(f"\nThe maximum distance is: {max_distance}")


if __name__ == "__main__":
    main()
