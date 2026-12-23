from collections import deque

from .microwave import Microwave


def find_possible_values(buttons: list[str]) -> set[int]:
    queue = deque([(0, 0)])  # value, step
    seen_values = {0}

    while queue:
        value, step = queue.popleft()

        # Part 1 condition
        # max_steps = 3

        # if step == max_steps:
        #     continue

        for button in buttons:
            # Yes, a pure function was a better fit for this task.
            # Sticking with OOP to remember that.
            microwave = Microwave(value)
            microwave.process_button(button)
            next_value = microwave.displayed_value

            # Part 2 change
            if next_value in seen_values or len(str(next_value)) > 4:
                continue

            seen_values.add(next_value)
            queue.append((next_value, step + 1))

    return seen_values


def main() -> None:
    buttons = input("Please enter the button sequence: ").strip().split()

    values_sum = sum(find_possible_values(buttons))

    print(f"The sum of every reachable number is: {values_sum}")


if __name__ == "__main__":
    main()
