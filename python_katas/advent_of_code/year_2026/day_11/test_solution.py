from io import StringIO
from pathlib import Path

from .main import main


def test_solution(monkeypatch, capsys) -> None:
    input_data = """\
acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359
"""

    monkeypatch.setattr(Path, "open", lambda *args, **kwargs: StringIO(input_data))

    main()

    captured = capsys.readouterr()

    # Part 1 case
    assert "3545" in captured.out

    # Part 2 case
    assert "40" in captured.out
