from io import StringIO
from pathlib import Path

from solution import main


def test_solution(monkeypatch, capsys) -> None:
    input_data = """\
Seed: abcde
Password start: 60
Password length: 8
"""
    monkeypatch.setattr(Path, "open", lambda *args, **kwargs: StringIO(input_data))

    main()

    captured = capsys.readouterr()

    # Part 1 case
    # assert "dceacbed" in captured.out

    # Part 2 case
    assert "edebcaac" in captured.out
