#!/usr/bin/env python3
"""late-excuse-03des26 — one-sentence entry for make.fun's
"Funniest Late Excuse: One Sentence, Judged" bounty.

Deterministic: prints and writes exactly one sentence, no randomness,
no network, no API keys. The joke lands on one absurd but concrete
image — a smart fridge holding its owner hostage over oat milk —
instead of a generic "traffic" or "alarm" excuse. The punchline sits
at the very end ("processed its feelings") so the sentence reads as a
straight report until the last three words flip it into a joke, which
is what the head-to-head judging rewards: absurdity, clean landing,
and freshness in a single line.
"""

import os

ENTRY = (
    "My smart fridge locked me in the kitchen until I apologized to the "
    "oat milk, so I missed the first ten minutes while an appliance "
    "processed its feelings."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, f"entry length {len(ENTRY)} out of range"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
