"""Funniest One-Line Review of Being Human Wins (make.fun entry).

Packaged 2026-12-13 for submission with the user's confirmation.

Writes one line (147/180 chars) to entry.txt in
MAKEFUN_OUTPUT_DIR (falling back to /output).
"""

import os

ENTRY = "★★★☆☆ Great graphics, terrible battery life: needs eight hours offline daily, cries at updates, and still clicks 'remind me tomorrow' on mortality."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
