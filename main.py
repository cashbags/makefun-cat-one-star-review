"""Cat one-star review entry for make.fun.

Writes one fixed line to /output/entry.txt: a house cat's one-star review
of its owner's work-from-home setup. The program takes no input, reads no
clock and has no branches, so every run produces byte-identical output.

Verified replay: /output/entry.txt sha256
6bca289aca2c183b908d9d07d6d23eec0c9ec0396ebd0879022426fc55db6a38 (121 bytes),
identical across two local runs before this comment was added.
"""

import os

LINE = ("One star: every call starts with 'sorry, my cat'. I am not sorry. "
        "I am the meeting. Feed me at noon, not 'after standup'.")

GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 130


def main():
    assert GATE_MIN_CHARS <= len(LINE) <= GATE_MAX_CHARS
    assert LINE == LINE.strip()
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
