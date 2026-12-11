#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth (variant 3).

Writes a single line, at most 140 characters, in the Moon's dry
review voice after four billion years of watching.
"""

import os

LINE = (
    "Four billion years watching: oceans rose, empires fell, "
    "tenants learned to wave back. Four stars; minus one for "
    "redecorating with smoke."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
