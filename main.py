"""One-line entry: writes the line to /output/entry.txt."""

import os

OUTPUT = "/output/entry.txt"

LINE = "It's on a sticky note in the notebook I bought to stop using sticky notes — at home, in a drawer, being very secure."


def main() -> None:
    assert LINE.strip() == LINE and "\n" not in LINE and len(LINE) <= 140
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    with open(OUTPUT, encoding="utf-8") as f:
        assert f.read() == LINE + "\n"


if __name__ == "__main__":
    main()
