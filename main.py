"""One Funny Line — a make.fun program/v1 entry.

The program writes a single funny line to /output/entry.txt.

The line is fixed on purpose: the entry *is* the line, and a fixed
output keeps the grader's two runs byte-identical (deterministic).
"""

from pathlib import Path

LINE = "I asked AI to write my resignation letter. It quit first."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
