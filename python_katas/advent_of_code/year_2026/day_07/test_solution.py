from io import StringIO
from pathlib import Path

from part_1 import main


def test_part_1(monkeypatch, capsys) -> None:
    input_data = """\
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
"""

    monkeypatch.setattr(Path, "open", lambda *args, **kwargs: StringIO(input_data))

    main()

    captured = capsys.readouterr()

    assert "10185,13797" in captured.out
