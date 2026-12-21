import pytest
from solution import Solution
from test_data import TEST_CASES_ALIGNED, TEST_CASES_ROTATED


@pytest.mark.parametrize(("grid", "expected"), TEST_CASES_ALIGNED)
def test_count_aligned_squares(grid, expected) -> None:
    assert Solution().count_aligned_squares(grid) == expected


@pytest.mark.parametrize(("grid", "expected"), TEST_CASES_ROTATED)
def test_count_rotated_squares(grid, expected) -> None:
    assert Solution().count_rotated_squares(grid) == expected
