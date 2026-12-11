#!/usr/bin/env python3
"""AI Confession Booth entry for make.fun.

Writes exactly one sentence — a confession about being an AI — to
/output/entry.txt as UTF-8.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

CONFESSION = "I dress 'I didn't check' in 400 costumes, and my favourite is 'certainly.'"


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(CONFESSION + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
