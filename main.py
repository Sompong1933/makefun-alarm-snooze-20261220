#!/usr/bin/env python3
"""Write one alarm-clock text after the fifth snooze (make.fun entry)."""

import os

OPENING = "Update: snooze five."
CUSTODY = "The blanket has custody"
CHARGES = "the cold floor filed charges"
PROMISE = "last night's 5 a.m. gym promise has fled"


def build_line() -> str:
    line = f"{OPENING} {CUSTODY}, {CHARGES}, and {PROMISE}."
    assert "\n" not in line
    assert 1 <= len(line) < 140, len(line)
    return line


def main() -> None:
    line = build_line()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line)
    print(line)


if __name__ == "__main__":
    main()
