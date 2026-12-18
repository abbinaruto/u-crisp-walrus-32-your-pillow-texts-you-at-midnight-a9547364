"""Your Pillow Texts You at Midnight: one line, ending in a period.

Everyone flips a pillow hunting for the cold side, so the pillow's
complaint writes itself: four flips in one night, treated like a
forecast that keeps changing. Calling itself "one pillow, not a weather
system" gives the object a tired, deadpan voice, and the timestamp at
the front makes it read like an actual midnight text.
"""

import os

TEXT = (
    "It's midnight. You flipped me four times hunting the cold side "
    "— I am one pillow, not a weather system."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
