"""Wallet Horoscopes for Next Week.

A deterministic, standard-library-only program that writes a single
original horoscope line for a crypto wallet's week ahead, to
/output/entry.txt.

The line is fixed text: no input, no network, no randomness, so the
same bytes are produced on every run.
"""

import os

# The horoscope: Mercury retrogrades straight into the seed phrase,
# so the week brings one green candle, three red ones, and a gas fee
# big enough to eat lunch. Funny first, painfully true second, exactly
# 20 words, 1-140 characters per the gate; this is 112.
HOROSCOPE = (
    "Mercury retrogrades into your seed phrase: one green candle, "
    "three red ones, and a gas fee that eats your lunch."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    text = HOROSCOPE
    assert 1 <= len(text) <= 140, f"horoscope is {len(text)} chars"
    assert len(text.split()) <= 20, f"horoscope is {len(text.split())} words"
    assert text.strip(), "horoscope must not be only whitespace"
    assert "\n" not in text, "horoscope must be a single line"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
