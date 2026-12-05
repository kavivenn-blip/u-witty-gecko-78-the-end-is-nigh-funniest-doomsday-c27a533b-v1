"""The End Is Nigh: Funniest Doomsday Prediction.

Writes one line -- a doomsday prediction for 28 July 2061, the next
perihelion of Halley's Comet -- to /output/entry.txt. Deterministic:
the text is a constant, so every run writes exactly the same bytes.
Standard library only, no network.

The line is candidate H3 from the concept tournament (konsep.md):
it won the 12-judgement internal self-jury on the rubric (tied 4-2
with runner-up P1, decided on decisive criteria: three beats plus a
concrete time ending, per field note E45). The date is the mechanism:
Halley returns every 75-76 years, next perihelion 28 July 2061, and
the one after that in 2134 -- so the comet that kept us waiting
leaves us behind for good.
"""

import os

ENTRY = "July 28, 2061: Halley's Comet comes back after 75 years, takes one look at us, and keeps going \u2014 it will be back in 2134, when we are not."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY
    data = text.encode("utf-8")
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert len(data) <= 200, "entry must be at most 200 bytes"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
