#!/usr/bin/env python3
"""Rent Money Squeeze — one line to your past self before that trade.

Writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt), UTF-8, with no trailing newline.
"""

import os

LINE = "Past me, 02:47 — don't short it 20x at $0.42 with the rent money. It squeezes to $4.20 by Friday and your liquidation becomes the group-chat screenshot."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    data = LINE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    print(f"Wrote {len(data)} bytes to {path}")


if __name__ == "__main__":
    main()
