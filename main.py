#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You.

The houseplant's one-line performance review of its caretaker, in the
plant's own voice -- honest about the watering, the light and the neglect.

Writes the review to $MAKEFUN_OUTPUT_DIR/entry.txt (1-199 characters).
Stdlib only.
"""

import os

LINE = (
    # 114 characters -- inside the 1-199 gate, one line, plant's voice.
    "He waters me when he remembers, talks to me like I'm his therapist, "
    "and wonders why I keep auditioning for compost."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
