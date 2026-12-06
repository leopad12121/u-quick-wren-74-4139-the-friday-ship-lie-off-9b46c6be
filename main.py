#!/usr/bin/env python3
"""The Friday Ship Lie-Off.

Writes a single line of at most 140 characters to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt): the most
convincing lie a developer tells themselves right before shipping
on a Friday.

Stdlib only, deterministic, no network. The gate requires UTF-8 text of
1 to 140 characters, not only white space.
"""

import os

ENTRY = (
    "I'll merge it at 4:59, the CI takes 11 minutes, and by the "
    "time it lands everyone's at the pub and the graphs will look fine."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
