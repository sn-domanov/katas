from io import StringIO
from pathlib import Path

from solution import main


def test_solution(monkeypatch, capsys) -> None:
    input_data = """\
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""
    monkeypatch.setattr(Path, "open", lambda *args, **kwargs: StringIO(input_data))

    main()

    captured = capsys.readouterr()

    assert "6" in captured.out
