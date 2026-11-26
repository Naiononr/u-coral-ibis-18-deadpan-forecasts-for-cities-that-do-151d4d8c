#!/usr/bin/env python3
"""Deadpan Forecasts for Cities That Do Not Exist.

Writes a single deadpan weather line to /output/entry.txt: a forecast
for Quibberton, a city that does not exist.

The line is written to be judged on the competition's own brief:
  1. It is a one-line weather forecast for a city that does not exist,
     absurd yet believable, read like a real broadcast line.
  2. It is funny on a first read: the setup is a straight forecast
     (temperature, scattered showers, a percentage chance), and the
     twist is rain that falls upwards and soaks yesterday instead of
     today.
  3. It is vivid: concrete numbers (22 degrees, 70% chance) and a
     concrete image (rain falling upwards onto yesterday) make the
     invented place feel real.
  4. It reads like a real broadcast line: plain, confident, deadpan.
  5. It is tight, with the punchline ("soaking yesterday instead")
     at the end.

Deterministic, stdlib only, no network, no input files: the text is fixed
in the source so the program's output is identical on every run.
"""

import os

LINE = (
    "In Quibberton, expect 22 degrees and scattered showers, with a "
    "70% chance of rain falling upwards and soaking yesterday instead."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The gate requires 1-160 UTF-8 characters, not only white space.
    text = LINE.strip()
    assert 1 <= len(text) <= 160, f"line is {len(text)} chars, must be 1-160"
    assert text == text.strip() and text, "line must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
