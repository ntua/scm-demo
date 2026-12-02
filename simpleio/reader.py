"""simpleIO: reading text files."""


def read_lines(path, errors="strict"):
    with open(path, encoding="utf-8", errors=errors) as f:
        return [line.rstrip("\n") for line in f]


def count_lines(path):
    return len(read_lines(path))
