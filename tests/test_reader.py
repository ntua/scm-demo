from simpleio.reader import read_lines


def test_read_lines(tmp_path):
    p = tmp_path / "a.txt"
    p.write_text("one\ntwo\n")
    assert read_lines(p) == ["one", "two"]
