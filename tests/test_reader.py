from simpleio.reader import read_lines


def test_read_lines(tmp_path):
    p = tmp_path / "a.txt"
    p.write_text("one\ntwo\n")
    assert read_lines(p) == ["one", "two"]


def test_count_lines_counts_blank_lines(tmp_path):
    from simpleio.reader import count_lines
    p = tmp_path / "b.txt"
    p.write_text("one\n\nthree\n")
    assert count_lines(p) == 3
