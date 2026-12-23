import pytest

from .main import main
from .microwave import Microwave


@pytest.mark.parametrize(
    ("displayed_value", "button", "expected"),
    (
        (0, "[3]", 3),
        (3, "[3]", 33),
        (0, "[*11]", 0),
        (123, "[*11]", 1353),
        (118, "[/7]", 16),
        (16, "[/7]", 2),
        (101, "[1->8]", 808),
        (0, "[0->8]", 8),
        (123, "[oct]", 173),
        (173, "[oct]", 255),
        (26, "[bksp]", 2),
        (2, "[bksp]", 0),
        (0, "[bksp]", 0),
    ),
)
def test_process_button(displayed_value, button, expected) -> None:
    microwave = Microwave(displayed_value)

    microwave.process_button(button)

    assert microwave.displayed_value == expected


def test_main(monkeypatch, capsys) -> None:
    input_data = "[9] [*9] [/2] [1->9] [oct] [bksp]"

    monkeypatch.setattr("builtins.input", lambda *args: input_data)

    main()

    captured = capsys.readouterr()

    # Part 1 case
    # assert "4268" in captured.out

    # Part 2 case
    assert "35332647" in captured.out
