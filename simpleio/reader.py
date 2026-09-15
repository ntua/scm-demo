"""simpleIO: reading text files."""


def read_all(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def read_lines(path):
    with open(path, encoding="utf-8") as f:
        return f.read().splitlines()
