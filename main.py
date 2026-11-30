#!/usr/bin/env python3
"""The Funniest Deadline Excuse — writes one deadline excuse to entry.txt."""

import os

EXCUSE = "My AI agent shipped it on time — the time zone it picked was 'eventually'."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
