"""Replied in a Dream: one-line excuse for a late reply.

Writes the entry line to /output/entry.txt (falling back to a local
entry.txt when /output is not available, for local runs).
"""

import os

ENTRY = (
    "Sorry I'm late — I replied in a dream, then spent the morning "
    "waiting for you to thank me for it."
)


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
