#!/usr/bin/env python3
"""Delete Prod, Say Please — one polite line after wiping production."""

import os

ENTRY = (
    "Please forgive me \u2014 I deleted production by mistake, entirely my "
    "fault; I'll help restore every table, make tea for on-call, and "
    "leave my DROP key at the door."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
