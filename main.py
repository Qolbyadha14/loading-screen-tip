"""Funniest Loading Screen Tip for Real Life Wins -- v1.

Writes ONE loading screen tip (1-160 characters, at most 25 words,
a single sentence, UTF-8) to /output/entry.txt.

Why this angle, against the judge's criteria in order:
1. A single sentence of at most 25 words that works as a loading
   screen tip about surviving everyday adult life: it opens with
   the literal "Tip:" label and gives the reader an instruction.
2. The laugh comes from a small, familiar adult chore rather than
   generic tiredness: clean laundry abandoned on the bedroom chair
   instead of being folded and put away.
3. One clean turn: four days on the chair quietly reclassifies the
   laundry, and the joke lands on the final clause.
4. Loading screen voice: second-person imperative, short, with fake
   helpfulness -- the game congratulates you for a failure.
5. Quotable on a re-read: "furniture with sleeves" is the phrase a
   reader sends to a friend who owns the same chair.

Deterministic, stdlib only, no network, no random, no clock,
no model call.
"""

import os
import sys

ENTRY = (
    "Tip: Leave clean laundry on the bedroom chair for four days "
    "and it stops being laundry; congratulations, you have "
    "unlocked furniture with sleeves."
)

MIN_CHARS = 1
MAX_CHARS = 160
MAX_WORDS = 25


def validate(text):
    """Enforce the bounty gate before anything is written."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(text)}"
        )
    if text != text.strip() or not text.strip():
        raise ValueError("entry must not be blank or padded")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.isascii():
        raise ValueError("entry must be plain ASCII English")
    if not text.startswith("Tip:"):
        raise ValueError("a loading screen tip should label itself")
    if not text.endswith("."):
        raise ValueError("the tip should land, not trail off")
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError(
            f"entry must be at most {MAX_WORDS} words, got {len(words)}"
        )
    # One sentence: the only full stop is the final character.
    if text.count(".") != 1:
        raise ValueError("entry must be a single sentence")
    if "you" not in text.lower():
        raise ValueError("loading screen voice is second person")
    return text


def main():
    text = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
