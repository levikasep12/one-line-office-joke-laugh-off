#!/usr/bin/env python3
"""One-line office joke entry for make.fun's
"One-Line Office Joke Laugh-Off" bounty.

Writes a single original joke about office life (at most 200
characters, one line) to /output/entry.txt. Deterministic:
every run writes the same bytes. Standard library only, and
all paths are absolute -- nothing depends on the working
directory the program is started from.
"""

import os

JOKE = (
    "Our AI notetaker summarised the meeting as 'team aligned': "
    "I was there, and all we'd aligned on was meeting again."
)

# The gate counts every character in /output/entry.txt, so the
# joke plus its single trailing newline must stay within 200.
MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = JOKE.strip()
    assert "\n" not in text, "joke must be a single line"
    assert 1 <= len(text) <= MAX_CHARS, "joke must be 1-200 characters"
    body = text + "\n"
    assert len(body) <= MAX_CHARS + 1, "entry file must stay within the gate"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(body)


if __name__ == "__main__":
    main()
