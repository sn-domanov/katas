import sys
from collections import Counter
from math import prod


class Solution:
    def product_of_most_common_v1(self, nums: list[int]) -> int:
        n = 3

        counter = Counter(nums)

        return prod([num for num, _ in counter.most_common(n)])

    def product_of_most_common_v2(self, nums: list[int]) -> int:
        n = 3

        counter: dict[int, int] = {}

        for num in nums:
            counter[num] = counter.get(num, 0) + 1

        most_common = sorted(counter, key=lambda num: counter[num], reverse=True)[:n]

        return prod(most_common)

    def product_of_least_common_v1(self, nums: list[int]) -> int:
        n = 3

        counter = Counter(nums)

        least_common = [num for num, _ in counter.most_common()[: -n - 1 : -1]]

        return prod(least_common)

    def product_of_least_common_v2(self, nums: list[int]) -> int:
        n = 3

        counter: dict[int, int] = {}

        for num in nums:
            counter[num] = counter.get(num, 0) + 1

        least_common = sorted(counter, key=lambda num: counter[num])[:n]

        return prod(least_common)


def main() -> None:
    print("Please enter the list of IDs to analyze:")

    nums = [int(num) for num in sys.stdin.read().split()]

    solution = Solution()

    print(
        "\nThe product of three most common IDs is:",
        solution.product_of_most_common_v2(nums),
    )
    print(
        "The product of three least common IDs is:",
        solution.product_of_least_common_v1(nums),
    )


if __name__ == "__main__":
    main()
