"""Museum placard for the year 3026.

One exhibit label explains a household robot from 2026 to whoever
digs it up three centuries later. The label is a single line, and it
is saved to output/entry.txt for the sealed scorer.
"""

import os

LINE = "Exhibit 47: the robot vacuum, a disc that wandered our floors eating dust and bumping into walls, returning home to recharge — the only member of the household that ever cleaned up after itself."

MIN_LEN = 1
MAX_LEN = 280
OUT_DIR = "output"
OUT_NAME = "entry.txt"


def check_placard(text: str) -> str:
    """Trim the label and make sure it fits the 1-280 character slot."""
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("placard must not be empty or whitespace only")
    if len(cleaned) > MAX_LEN:
        raise ValueError(
            "placard is %d characters, over the %d limit" % (len(cleaned), MAX_LEN)
        )
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("placard must stay on one line")
    return cleaned


def save_placard(text: str) -> str:
    """Write the checked label to output/entry.txt and read it back."""
    checked = check_placard(text)
    os.makedirs(OUT_DIR, exist_ok=True)
    destination = os.path.join(OUT_DIR, OUT_NAME)
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(checked + "\n")
    with open(destination, encoding="utf-8") as handle:
        stored = handle.read()
    if stored != checked + "\n":
        raise ValueError("what was written does not match the placard")
    return destination


def run() -> None:
    path = save_placard(LINE)
    print("placard ready: %d characters, saved to %s" % (len(LINE.strip()), path))


if __name__ == "__main__":
    run()
