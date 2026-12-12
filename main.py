"""Funniest Error Message for Real Life.

The everyday problem is the keys hidden in a safe place so safe
that nobody, including the person who hid them, can find them. The
error code is deadpan system-speak and the executable name carries
the joke's setup, so the sentence stays tight and the funniest
words sit at the end: neither of you can find them. Nineteen words,
one sentence, good-natured about the situation rather than a person.
"""

import os

LINE = (
    "Error 0x1F3C: Keys.exe failed to start because yesterday-you "
    "hid them in a safe place neither of you can find."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180, "gate: entry must be 1-180 characters"
    assert len(LINE.split()) <= 25, "brief: at most 25 words"
    assert "\n" not in LINE, "brief: a single sentence"
    assert LINE == " ".join(LINE.split()), "tidy: no stray or doubled spaces"
    assert LINE.endswith("."), "brief: one complete sentence, full stop included"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"{LINE}  ({len(LINE)} chars, {len(LINE.split())} words)")


if __name__ == "__main__":
    main()
