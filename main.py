"""Alarm-clock review entry for make.fun.

Writes one review line to /output/entry.txt.
"""
import os

# A five-star review, technically, and a cry for help.
ENTRY = "Five stars: it has never let me down once, which is why it now lives unplugged in a drawer, out of respect and fear."
MAX_CHARS = 140


def main():
    assert 0 < len(ENTRY) <= MAX_CHARS
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
