"""simpleIO: writing text files."""


def write_lines(path, lines):
    with open(path, "w") as f:
        if lines:
            f.write("\n".join(lines) + "\n")


def write_csv(path, rows):
    import csv
    with open(path, "w", encoding="utf-8", newline="") as f:
        csv.writer(f).writerows(rows)
