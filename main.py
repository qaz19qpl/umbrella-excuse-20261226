#!/usr/bin/env python3
"""Write the umbrella's shameless excuse as one sentence to entry.txt."""

import os
import sys

SENTENCE = (
    "I didn't snap, I resigned on the spot: a gust grabbed me from behind, "
    "a curb puddle soaked my last dry rib, and your sprint to the 9am meeting "
    "deserved applause, not shelter."
)


def validate(sentence):
    """Check the entry is a single sentence within the length limit."""
    assert isinstance(sentence, str), "sentence must be text"
    assert sentence == sentence.strip(), "no leading or trailing whitespace"
    assert sentence.strip(), "sentence must not be only whitespace"
    assert 1 <= len(sentence) <= 200, "sentence must be 1-200 characters"
    assert "\n" not in sentence and "\r" not in sentence, "must be one line"
    assert sentence.endswith("."), "sentence must end with a period"
    body = sentence[:-1]
    assert "." not in body, "only one terminal period allowed"
    assert "!" not in sentence and "?" not in sentence, "single sentence only"
    assert "  " not in sentence, "no double spaces"
    assert "\t" not in sentence, "no tabs"
    assert all(ord(ch) >= 32 for ch in sentence), "no control characters"
    # UTF-8 encodability check
    sentence.encode("utf-8")


def output_path():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    local_dir = os.path.join(os.getcwd(), "output")
    try:
        os.makedirs(local_dir, exist_ok=True)
    except OSError:
        pass
    return os.path.join(local_dir, "entry.txt")


def main():
    validate(SENTENCE)
    path = output_path()
    payload = SENTENCE + "\n"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(payload)
    # Read back and verify exactly what landed on disk.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    assert written == payload, "readback does not match intended entry"
    assert written.endswith("\n") and not written.endswith("\n\n"), (
        "entry must end with exactly one newline"
    )
    assert written.count("\n") == 1, "entry must contain exactly one newline"
    assert written[:-1] == SENTENCE, "entry content mismatch"
    validate(written[:-1])
    return 0


if __name__ == "__main__":
    sys.exit(main())
