from io import StringIO
from pathlib import Path

from .main import main


def test_solution(monkeypatch, capsys) -> None:
    input_data = """\
...#..
......
F...F.
L..7..
......
...#..
"""

    monkeypatch.setattr(Path, "open", lambda *args, **kwargs: StringIO(input_data))

    main()

    captured = capsys.readouterr()

    assert "290521" in captured.out
