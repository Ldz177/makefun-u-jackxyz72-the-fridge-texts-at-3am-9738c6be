#!/usr/bin/env python3
"""The Fridge Texts at 3AM — one line, written to /output/entry.txt.

Chosen from 26 candidates by pairwise elimination (see CANDIDATES.md).
Why this line won the bracket:

* It is unmistakably a text sent at 3am — the hour is the punchline, not
  decoration. The fridge is filing a grievance the moment it comes due.
* Dry and slightly needy, per the brief: it watched you shelve the empty
  pitcher for "future-you" and has been waiting to collect.
* Relatable without needing a roommate, a diet, or a specific leftover:
  everyone has deferred a small chore to a future self who then shows up
  thirsty at 3am.
* Fresh angle: not the crowded "stop opening me / leftovers are crying /
  I saw you steal the cheese" pool. The owner is billed by their own
  past self; the fridge is just the debt collector.
* Tight: three short beats, twist last ("you're future-you"), nothing
  explained. Lowercase throughout, like an actual 3am text.
"""

import os

# Final line (CANDIDATES.md, candidate 14a). Kept as one literal so the
# submitted text is exactly what was judged in the bracket — no string
# assembly that could drift.
ENTRY = (
    "you put the empty Brita back in me for future-you to deal with. "
    "it's 3am. congratulations, you're future-you."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    """Write the single entry line as UTF-8, creating /output if needed."""
    line = ENTRY.strip()
    assert 1 <= len(line) <= 160, f"entry must be 1-160 chars, got {len(line)}"
    assert "\n" not in line, "entry must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
