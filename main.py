"""Not an Emergency — a one-line excuse from a phone battery at 12%.

The angle: the battery didn't fail, it's hoarding its last 12% as an
emergency fund and has judged its owner unworthy of the withdrawal.
Smug, in the battery's own voice, insult saved for the final word.
"""

import os

LINE = "I didn't die at 12%. That's my emergency fund, and you're not an emergency."
OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS, MAX_CHARS = 1, 140  # competition gate for the entry line


def main() -> None:
    # Self-check: fail loudly rather than write an entry the gate rejects.
    assert "\n" not in LINE, "entry must be a single line"
    assert MIN_CHARS <= len(LINE) <= MAX_CHARS, (
        f"entry length {len(LINE)} outside {MIN_CHARS}-{MAX_CHARS} gate"
    )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
