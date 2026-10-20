"""simpleIO: writing text files."""


def write_lines(path, lines):
    with open(path, "w") as f:
        if lines:
            f.write("\n".join(lines) + "\n")


def write_csv(path, rows):
    with open(path, "w", encoding="utf-8") as f:
        for row in rows:
            f.write(",".join(str(x) for x in row) + "\n")
