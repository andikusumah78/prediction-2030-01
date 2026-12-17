"""Write one funny, realistic one-line prediction about the world in 2030.

The entry is a single wholesome line, at most 160 characters, written to
/output/entry.txt exactly as the bounty gate expects.
"""

import os

# One tight line: a believable 2030 routine with a gentle, wry twist.
LINE = (
    "By 2030, my self-driving car will drop me at the gym, circle the "
    "block, and know perfectly well I am hiding in the bakery."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
