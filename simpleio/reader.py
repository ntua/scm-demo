"""simpleIO: reading text files."""


def read_lines(path, encoding="utf-8"):
    with open(path, encoding=encoding) as f:
        return [line.rstrip("\n") for line in f]


def count_lines(path):
    return len(read_lines(path))
