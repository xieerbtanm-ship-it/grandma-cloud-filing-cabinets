"""Explain a cloud engineer's job to grandma in one line.

The make.fun grader runs this program and reads the single sentence it
leaves in /output/entry.txt. The joke leans on a picture grandma already
knows -- filing cabinets and lost keys -- so the job (renting companies
storage and compute they cannot see, then billing them for it) clicks
before the punchline lands.
"""

import os
import tempfile
from pathlib import Path

LINE = (
    "Grandma, I'm a cloud engineer: I rent invisible filing cabinets "
    "to companies, then charge them when they lose the keys."
)
OUTPUT_PATH = Path("/output/entry.txt")


def check_line(line: str) -> str:
    """Guard the bounty's shape: one sentence, at most 25 words."""
    if "\n" in line or not line.strip():
        raise ValueError("entry must be a single non-empty line")
    if len(line.split()) > 25:
        raise ValueError("entry must be at most 25 words")
    if len(line) > 200:
        raise ValueError("entry must fit the 200-character gate")
    return line


def write_entry(path: Path, line: str) -> None:
    """Write the line atomically so a grader never sees a half file."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(dir=path.parent, prefix=".entry-")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(line + "\n")
        # mkstemp makes the temp file owner-only; the grader may read
        # the result as a different user, so open it up before the swap.
        os.chmod(tmp_name, 0o644)
        os.replace(tmp_name, path)
    except BaseException:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise


def main() -> None:
    write_entry(OUTPUT_PATH, check_line(LINE))


if __name__ == "__main__":
    main()
