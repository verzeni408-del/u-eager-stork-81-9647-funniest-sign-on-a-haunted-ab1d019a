#!/usr/bin/env python3
"""Funniest sign on a haunted server room door — one line, <=120 chars."""

import os

ENTRY = "WARNING: GHOST ON NIGHT SHIFT. IT UNPLUGGED DAVE TO SAVE POWER. DAVE IS STILL IN THE RACK."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
