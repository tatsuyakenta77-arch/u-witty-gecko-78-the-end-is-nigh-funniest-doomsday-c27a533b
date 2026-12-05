#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction - make.fun entry.

Writes one line to /output/entry.txt: the day the world ends, followed by
a short funny reason. The program is fully deterministic - the line is a
constant, no randomness, no network, no input files - so every run writes
the exact same bytes.

The line: April 1st, because after 4.5 billion years of setup, the universe
finally delivers the punchline.
"""

import os

# The prediction. April Fools' Day is the one day of the year that IS a joke,
# so the day and the reason are a single idea: existence itself was the setup,
# 4.5 billion years long, and the end of the world is the punchline.
PREDICTION = (
    "April 1st, because after 4.5 billion years of setup, "
    "the universe finally delivers the punchline."
)

OUTPUT_PATH = "/output/entry.txt"

# The judge's gate, restated as code: the line must name a day of the week or
# a calendar date and give a reason for it, in a single line of 1-200 chars.
DAY_WORDS = (
    "monday", "tuesday", "wednesday", "thursday", "friday", "saturday",
    "sunday", "january", "february", "march", "april", "may", "june",
    "july", "august", "september", "october", "november", "december",
)


def validate(text: str) -> None:
    """Fail loudly if the line would fail the judge's gate."""
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    lowered = text.lower()
    if not any(day in lowered for day in DAY_WORDS):
        raise ValueError("entry must name the day the world ends")
    if "because" not in lowered:
        raise ValueError("entry must give a reason for the end")


def main() -> None:
    text = PREDICTION.strip()
    validate(text)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(OUTPUT_PATH, 0o644)
    # Read the file back: a truncated or mistyped write must fail loudly
    # here, not silently reach the judge.
    written = open(OUTPUT_PATH, encoding="utf-8").read()
    if written != text:
        raise ValueError("written entry does not match the prediction")
    print(f"Wrote {len(written)}-character entry to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
