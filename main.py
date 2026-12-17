"""Explain a cloud engineer's job to grandma in one line.

Writes the single entry sentence to /output/entry.txt, which is where
the make.fun grader looks for it.
"""

import os

LINE = (
    "Grandma, I'm a cloud engineer: I rent invisible filing cabinets "
    "to companies, then charge them when they lose the keys."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
