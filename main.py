#!/usr/bin/env python3
"""Late Line, Big Laugh -- writes one late-to-work excuse to /output/entry.txt.

The entry is a single line: a fresh, specific excuse with a concrete number
and a concrete-artifact punchline, kept well inside the 1-140 character gate.
"""

import os

ENTRY = "The delivery drone left my shoes on the wrong balcony, so I spent 41 minutes negotiating their return with a very territorial cat."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
