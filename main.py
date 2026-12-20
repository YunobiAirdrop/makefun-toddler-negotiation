"""Toddler's One-Line Negotiation: write the toddler's line to entry.txt."""

import os
from pathlib import Path

LINE = (
    "Mama, I'll eat 3 broccoli trees if they wear ketchup pants "
    "and get 2 dips—naked broccoli is too scary to bite."
)


OUTPUT_NAME = "entry.txt"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / OUTPUT_NAME).write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
