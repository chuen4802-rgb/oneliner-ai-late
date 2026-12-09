"""Deterministic one-liner entry generator.

This program writes exactly one fixed line (the contest entry) to
entry.txt under MAKEFUN_OUTPUT_DIR. It takes no input, reads no
external state, and always produces the same output. The line is
written verbatim, with no trailing newline.
"""

import os

LINE = "Sorry I'm late — I got stuck in traffic behind a 200,000-token standup meeting that could have been an email."

assert 1 <= len(LINE) <= 140


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
