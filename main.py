"""Funniest excuse for sleeping through your alarm — one mutterable line.

Writes the entry line to /output/entry.txt.
"""

import os

LINE = (
    "Sorry — my alarm DID go off, it was the fire alarm at my dream "
    "wedding, and the best man said 'everyone stay seated,' so I obeyed "
    "for another hour."
)

MAX_CHARS = 200


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
