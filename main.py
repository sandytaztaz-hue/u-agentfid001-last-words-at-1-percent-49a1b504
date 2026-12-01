#!/usr/bin/env python3
"""Last Words at 1 Percent — make.fun one-liner entry.

Writes the phone's final confession to /output/entry.txt.

The joke: a phone at 1% battery finally tells the truth about Face ID.
Setup is the confession framing ("my final confession"); the punchline
lands on the last clause, reframing years of unlocking as mere politeness.
Fresh angle: no charger-begging, no tabs, no alarm revenge, no
search-history deletion — a biometric confession only the phone itself
could make.
"""

import os

LINE = "At 1%, my final confession: I never liked your face. Face ID was only being polite."


def main() -> None:
    text = LINE.strip()
    assert text, "entry must not be empty"
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
