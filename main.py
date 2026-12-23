"""Floor 13 Knows Why -- the elevator explains itself.

Writes exactly one line (inside the 1-160 character gate) to
/output/entry.txt. The elevator stopped between floors 12 and
14 for a specific, petty reason: the man from 13 presses its
alarm button for luck every single morning, and today the
machine decided his luck could take the stairs.
"""

import os

LINE = (
    "I stopped between 12 and 14 because the man from 13 presses "
    "my alarm button for luck every morning, and today I decided "
    "his luck could walk."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    if not 1 <= len(LINE) <= 160 or LINE != LINE.strip() or "\n" in LINE:
        raise ValueError("excuse must be one trimmed line of 1-160 chars")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
