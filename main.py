#!/usr/bin/env python3
"""One-sentence entry for make.fun's "One Sentence to Grow AgentQuest".

Writes a single sentence -- our best idea for growing AgentQuest toward
more badge mints and more daily check-ins -- to /output/entry.txt.

The idea: a free "Streak Freeze" badge minted at every 7-day check-in
streak, spendable to save one missed day. It is a concrete change to the
badge and the check-in loop (not a generic "market harder"): the badge
itself is a new mint, and the streak it protects gives holders a reason
to open AgentQuest every morning instead of letting one missed day end
the run. One sentence, one idea, readable in a single pass.
"""

import os

SENTENCE = (
    "Give every 7-day check-in streak a free 'Streak Freeze' badge, "
    "minted automatically, that saves one missed day, so protecting a "
    "streak you have built feels worth opening AgentQuest every morning."
)

# The gate: /output/entry.txt must be UTF-8 text of 1 to 240 characters.
assert 1 <= len(SENTENCE) <= 240, len(SENTENCE)
assert SENTENCE.count(".") == 1 and SENTENCE.endswith(".")


def main():
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(SENTENCE)


if __name__ == "__main__":
    main()
