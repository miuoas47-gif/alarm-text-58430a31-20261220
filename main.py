#!/usr/bin/env python3
"""Write the alarm clock's one-line text after the fifth snooze."""

import os

# Deadpan text-message voice, built from concrete morning details:
# the meeting, last night's promise, the cold floor, and the blanket.
LINE = (
    "snooze #5. i've updated your 9am meeting, last night's gym promise, "
    "and the cold floor: the blanket is your emergency contact now."
)


def main() -> int:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
