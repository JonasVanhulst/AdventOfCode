from aoc.io import Puzzle


def test_basics():
    p = Puzzle("1 2\n3 -4\n\n5")
    assert p.numbers() == [1, 2, 3, -4, 5]
    assert len(p.blocks()) == 2
    assert Puzzle("ab\ncd").columns() == ["ac", "bd"]
    assert Puzzle("12\n34").int_grid() == [[1, 2], [3, 4]]
