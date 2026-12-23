# SPDX-License-Identifier: MIT
"""The 2 AM Fridge Excuse: write one excuse line to entry.txt.

The bounty gate is a single UTF-8 line of 1-100 characters in
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set), with no
trailing newline. The fridge pleads its warranty: it has the security
footage, but embarrassing the owner is not covered.
"""

import os
import stat

LINE = "I have security footage, but our warranty doesn't cover embarrassing the owner."


def validate_line(line: str) -> bytes:
    """Check the gate rules and return the exact UTF-8 bytes to write."""
    if not 1 <= len(line) <= 100:
        raise ValueError("entry line must be 1-100 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    return line.encode("utf-8")


def main() -> None:
    data = validate_line(LINE)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, data)
    finally:
        os.close(fd)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
