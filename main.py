#!/usr/bin/env python3
"""Entry for make.fun bounty: Your Houseplant's One-Line Review of You.

Writes the chosen one-line houseplant review to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Python standard library only; deterministic output.
"""

import os
import stat

ENTRY = (
    "He named me Fern, forgot to water Fern, then blamed Fern for "
    "being dramatic. HR has been notified. I am HR."
)

# --- Candidates considered (duel vs the judge brief: plant voice first,
# --- then comic timing, then originality, then economy) ---
# 1. "Two stars. My owner waters me like he's apologizing to an ex --
#    too much, too late, and somehow I still feel ignored."
#    Strong plant voice, but the apologizing-to-an-ex metaphor is familiar.
# 2. "I asked for sunlight. He gave me a window, a YouTube tutorial,
#    and a pep talk. I'm still dying, but I'm informed."
#    Good escalation and timing, but the YouTube-tutorial beat is generic.
# 3. "Performance review: he talks to me daily, waters me monthly, and
#    Googles 'why is my plant sad' like the plant can't hear him."
#    Runner-up: neat triple beat and a specific observation; its punchline
#    lands softer than the winner's.
# 4. WINNER: "He named me Fern, forgot to water Fern, then blamed Fern
#    for being dramatic. HR has been notified. I am HR."
#    Most consistent plant voice (the plant filing an HR complaint), the
#    triple repetition of "Fern" builds the joke, and "I am HR" is the
#    freshest, cleanest punchline of the set.
# 5. "Three stars: great light, terrible follow-through. He buys me
#    friends I didn't ask for and forgets the one he already has."
#    Solid review format, but the "buys me friends" beat is muddled.
# The winner was picked because it leads on originality and comic timing
# while keeping every word tight; nothing in it is a familiar caretaking
# cliche (over/under-watering, sunlight) on its own.


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 199, "entry must be 1-199 characters"
    assert text.strip(), "entry must not be only whitespace"
    assert text == text.strip(), "entry must not have leading/trailing whitespace"
    assert "\n" not in text, "entry must be a single line"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
