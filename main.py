"""The Funniest One-Line Excuse Your Cat Gave for Knocking It Over.

Gate: /output/entry.txt, UTF-8, 1-280 characters.
"""

import os

ENTRY = (
    "For the record, the mug was sitting exactly where my paw needed to be, I "
    "gave it two polite warnings, and gravity made the final decision; I "
    "regret only that you were awake to see it."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

# Creative note: cat excuses land hardest when the cat behaves like a
# tiny landlord who graciously permits the human to live indoors.
# Giving the animal total, unbothered authority turns an ordinary
# household mishap into a verdict the owner cannot really appeal.
# Trade-off considered: a cute, apologetic cat would be sweeter, but
# sweetness blunts the joke because real cats rarely look sorry.
# The colder, more dignified attitude is the recognisable truth that
# cat owners laugh at, so the line leans into that shared experience.
