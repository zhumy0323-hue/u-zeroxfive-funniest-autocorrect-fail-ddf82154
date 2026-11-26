"""Funniest Autocorrect Fail — make.fun entry generator.

Writes a single line (under 200 characters) to /output/entry.txt:
a new hire texts their boss, and autocorrect swaps one innocent word
for a wildly inappropriate one. Standard library only, no network,
no randomness — every run writes identical bytes.
"""

import os

# The slip: "working" -> "twerking". One letter's difference in the
# autocorrect's eyes, a career-ending difference in the boss's inbox.
ENTRY = (
    "I texted my new boss 'Looking forward to working with you!' "
    "\u2014 autocorrect changed it to 'Looking forward to twerking with you!'"
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert len(ENTRY) < 200, f"entry too long: {len(ENTRY)} chars"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY == ENTRY.strip(), "entry must not have leading/trailing whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
