from dataclasses import dataclass
from typing import Literal, Self

Range = tuple[int, int]


def merge(ranges: list[Range]) -> list[Range]:
    if not ranges:
        return []

    ranges.sort()
    merged = [ranges[0]]

    for low, high in ranges[1:]:
        prev_low, prev_high = merged[-1]

        if low <= prev_high + 1:
            merged[-1] = (prev_low, max(prev_high, high))
        else:
            merged.append((low, high))

    return merged


@dataclass
class Operation:
    operator: Literal["+", "-"]
    operand: int
    condition: Literal["<", ">"] | None
    threshold: int | None

    @classmethod
    def parse(cls, line: str) -> Self:
        tokens = line.strip().split()

        operator = tokens[3]
        if operator not in ("+", "-"):
            raise ValueError(f"Unknown operator: {operator}")

        if operator == "+":
            operand = int(tokens[4])
        elif operator == "-":
            operand = int(tokens[2])
        else:
            raise ValueError(f"Unknown operator: {operator}")

        if "if" in tokens:
            condition = tokens[-2]
            if condition not in ("<", ">"):
                raise ValueError(f"Unknown condition: {condition}")
            threshold = int(tokens[-1])
        else:
            condition = None
            threshold = None

        return cls(operator, operand, condition, threshold)

    def execute(self, acc: int) -> int:
        if self.condition and self.threshold:
            if self.condition == "<" and not acc < self.threshold:
                return acc
            if self.condition == ">" and not acc > self.threshold:
                return acc

        if self.operator == "+":
            return acc + self.operand

        return self.operand - acc

    def reverse(self, ranges: list[Range]) -> list[Range]:
        previous: list[Range] = []

        for low, high in ranges:
            # Case 1: operation was skipped
            if self.threshold is not None and self.condition == "<":
                if high >= self.threshold:
                    previous.append((max(low, self.threshold), high))

            elif self.threshold is not None and self.condition == ">":
                if low <= self.threshold:
                    previous.append((low, min(high, self.threshold)))

            # Case 2: operation was executed
            if self.operator == "+":
                low -= self.operand
                high -= self.operand
            else:
                low, high = (
                    self.operand - high,
                    self.operand - low,
                )

            # Restrict the original accumulator to the condition.
            if self.threshold is not None and self.condition == "<":
                high = min(high, self.threshold - 1)

            elif self.threshold is not None and self.condition == ">":
                low = max(low, self.threshold + 1)

            if low <= high:
                previous.append((low, high))

        return merge(previous)
