#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December — make.fun entry.

Writes one exact Bitcoin price call plus one sentence of concrete
reasoning to /output/entry.txt for the Binance BTC/USDT daily close
on 7 December 2026. Stdlib only; deterministic output.
"""

import os
import stat

ENTRY = (
    "Bitcoin closes 7 December at $44,618 as buyers defend the $41,679 "
    "flash-crash low and Friday's $44,600 recovery high turns into the "
    "week's pivot after $3.6 billion of liquidations cleared leveraged longs."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    # Gate: the kit requires 1-240 UTF-8 characters, one exact price call.
    if not 1 <= len(ENTRY) <= 240:
        raise ValueError(f"entry is {len(ENTRY)} chars, must be 1-240")
    if ENTRY.count("closes 7 December at $") != 1:
        raise ValueError("entry must name exactly one price call")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    os.replace(tmp_path, OUTPUT_PATH)
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
