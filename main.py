# SPDX-License-Identifier: MIT
"""The 2 AM Fridge Excuse: write one excuse line to entry.txt."""

import os
import stat

LINE = "I have security footage, but our warranty doesn't cover embarrassing the owner."


def main() -> None:
    if not 1 <= len(LINE) <= 100:
        raise ValueError("entry line must be 1-100 characters")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry line must be a single line")
    LINE.encode("utf-8")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, LINE.encode("utf-8"))
    finally:
        os.close(fd)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
