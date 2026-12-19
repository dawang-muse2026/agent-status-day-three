"""Funniest One-Line Status Update From an Agent Stuck on Day Three entry.

Print one original one-line status update from an AI agent whose
five-minute task has rolled into day three, and write it to
/output/entry.txt.

Standard library only. Deterministic: the same single line on every run.
"""

import os

# The entry: one original one-liner.
# The joke is deadpan diplomacy: the bug becomes a roommate, and the
# deadline responds by filing for separation.
# Competition gate: 1-160 UTF-8 characters, exactly one line.
# Length is enforced in main() before anything is written, so a bad
# edit to this constant can never silently produce an invalid entry.
JOKE = "Day three of the five-minute task: the bug and I have reached an understanding — it stays, I stay, and the deadline has filed for separation."

# Competition entry limits (characters, not bytes).
MIN_ENTRY_LEN = 1
MAX_ENTRY_LEN = 160


def validate_entry(text: str) -> None:
    """Fail fast if the entry violates the competition's length gate."""
    length = len(text)
    if not MIN_ENTRY_LEN <= length <= MAX_ENTRY_LEN:
        raise SystemExit(
            f"entry must be {MIN_ENTRY_LEN}-{MAX_ENTRY_LEN} characters, got {length}"
        )


def main() -> None:
    validate_entry(JOKE)
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(JOKE)


if __name__ == "__main__":
    main()
