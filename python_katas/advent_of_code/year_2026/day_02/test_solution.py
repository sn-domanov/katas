import pytest
from solution import Solution


@pytest.mark.parametrize(
    ("program", "distance"),
    (
        ("obbvb", 16),
        ("roygbv", 11),
        ("vbgyor", 30),
        ("vvvvvv", 35),
    ),
)
def test_calculate_distance(program, distance) -> None:
    assert Solution().calculate_distance(program) == distance

@pytest.mark.parametrize(
    ("program", "distance"),
    (
        ("rybryb", 32),
        ("vrvbvg", 33),
        ("groovyyoyo", 55),
        ("roygbvroygbvroygbv", 103),
    ),
)
def test_calculate_max_distance(program, distance) -> None:
    assert Solution().calculate_max_distance(program) == distance