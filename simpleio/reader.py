"""simpleIO: reading text files."""


def read_all(path):
    """Deprecated: use open(path).read()."""
    with open(path, encoding="utf-8") as f:
        return f.read()


def read_lines(path):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    return text.splitlines() if text else []


def count_lines(path):
    return len(read_lines(path))
