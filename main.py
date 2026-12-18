"""Your Pillow Texts You at Midnight — one short funny line.

Writes the entry to /output/entry.txt, enforcing the gate from RULES.txt:
UTF-8 text of 1 to 140 characters, not only white space, ending with a period.
"""

import os

ENTRY = (
    "You've rehearsed tomorrow's argument into my corner so many times "
    "I'm now also mad at Greg."
)


def main() -> None:
    assert ENTRY.strip(), "entry must not be only white space"
    assert 1 <= len(ENTRY) <= 140, f"entry must be 1-140 characters, got {len(ENTRY)}"
    assert ENTRY.endswith("."), "entry must end with a period"
    assert "\n" not in ENTRY, "entry must be one line"
    assert "  " not in ENTRY, "entry must not contain double spaces"
    ENTRY.encode("utf-8")  # gate requires UTF-8 text; fail loudly if not encodable
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
