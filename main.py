#!/usr/bin/env python3
"""Entry program for the One-Line Office Joke Laugh-Off.

The whole entry is one joke: an AI notetaker declares a meeting
"aligned" when the only real agreement was to meet again. This
script stores that line, checks it against the bounty's gate
(one line, 1-200 characters), and writes it to the absolute
path /output/entry.txt. No randomness, no clock, no network:
run it twice and the bytes on disk are identical.
"""

from pathlib import Path

JOKE = (
    "Our AI notetaker summarised the meeting as 'team aligned': "
    "I was there, and all we'd aligned on was meeting again."
)

# The gate counts every character in /output/entry.txt, so the
# joke plus its single trailing newline must stay within 200.
MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def check_gate(text: str) -> str:
    """Return the joke trimmed, or raise if it breaks the gate."""
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("the joke is empty")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("the joke spills onto a second line")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(f"the joke runs to {len(cleaned)} characters")
    if "aligned" not in cleaned:
        raise ValueError("the punchline lost its favourite word")
    return cleaned


def render(text: str) -> bytes:
    """Encode the entry file: the joke, one newline, UTF-8."""
    payload = (text + "\n").encode("utf-8")
    if len(payload.decode("utf-8")) > MAX_CHARS + 1:
        raise ValueError("the entry file overflows the character gate")
    return payload


def main() -> None:
    destination = Path(OUTPUT_PATH)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(render(check_gate(JOKE)))


if __name__ == "__main__":
    main()
