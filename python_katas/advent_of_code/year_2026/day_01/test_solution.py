import pytest
from solution import Solution

nums = [
    57,
    57,
    55,
    57,
    76,
    78,
    57,
    45,
    43,
    78,
    43,
    76,
    43,
    78,
    57,
    45,
    57,
    76,
    43,
    43,
    76,
]


@pytest.mark.parametrize(
    "method",
    [
        Solution.product_of_most_common_v1,
        Solution.product_of_most_common_v2,
    ],
)
def test_product_of_most_common(method) -> None:
    assert method(Solution(), nums) == 186276


@pytest.mark.parametrize(
    "method",
    [
        Solution.product_of_least_common_v1,
        Solution.product_of_least_common_v2,
    ],
)
def test_product_of_least_common(method) -> None:
    assert method(Solution(), nums) == 193050
