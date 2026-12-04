#!/usr/bin/env python3
"""Entry for make.fun: The Excuse You Blurt Out After Wiping Production.

Writes one line (140 characters or fewer) to /output/entry.txt:
the excuse a developer blurts out the instant the production
database is gone.

Standard library only. Deterministic: the same line on every run.
No network access, no model calls.
"""

import os
from pathlib import Path

LINE = (
    "In my defense, I was only testing our disaster recovery plan, "
    "and the plan was a PDF named hope.pdf."
)


def main() -> None:
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
