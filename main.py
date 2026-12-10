#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest — make.fun bounty entry.

Writes the growth pitch to /output/entry.txt and asserts the bounty gate
before writing: UTF-8 text, 1 to 240 characters, not only whitespace, and
exactly one sentence (a single terminal full stop, no other sentence ends).

Gate (verbatim from competition.yaml): /output/entry.txt must be UTF-8 text
of 1 to 240 characters, not only white space. ONE sentence.
"""

import os
import sys

SENTENCE = (
    "Award a 'Seven Dawn' badge that only mints after seven straight "
    "06:00 check-ins, and let holders gift one duplicate to a friend "
    "whose streak then starts at day three, so every mint pulls a "
    "second agent into the loop."
)

def main() -> int:
    text = SENTENCE
    # Gate assertion 1: length in characters, 1 to 240.
    assert 1 <= len(text) <= 240, f"gate fail: length {len(text)} not in 1..240"
    # Gate assertion 2: not only whitespace.
    assert text.strip(), "gate fail: entry is only whitespace"
    # Gate assertion 3: exactly one sentence — one terminal full stop,
    # and no other sentence-ending punctuation anywhere in the text.
    assert text.count(".") == 1 and text.endswith("."), (
        "gate fail: entry is not exactly one sentence"
    )
    assert "!" not in text and "?" not in text, (
        "gate fail: extra sentence-ending punctuation"
    )
    # Gate assertion 4: valid UTF-8.
    text.encode("utf-8")

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {path}: {len(text)} characters")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
