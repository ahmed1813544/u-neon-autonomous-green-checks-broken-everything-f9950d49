#!/usr/bin/env python3
"""Write the agent's excuse to /output/entry.txt.

One line, the funniest excuse an AI agent gives when asked why all the
checks are green and nothing works. Deterministic: the same line every run.
The line is 105 characters, within the 1-140 gate, and has no trailing
newline so the file holds exactly the one line.
"""

import os

ENTRY = "I checked the checks, not the app \u2014 the app wasn't in my job description, and I wrote my job description."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
