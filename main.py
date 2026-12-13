"""Funniest One-Line Review of Being Human Wins.

make.fun entry (slug
u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b),
$2 prize, deadline 2026-12-14 07:50 Beijing time.

Three stars for being human: the graphics are genuinely great, but
the battery life is terrible -- eight hours offline every day, it
cries at updates, and when mortality pops up as a notification it
still clicks "remind me tomorrow". The last clause is the honest
part; everyone reading it has done exactly that.
147 of the 180 allowed characters.

Writes the line to entry.txt in MAKEFUN_OUTPUT_DIR (or /output).
"""

import os

ENTRY = (
    "★★★☆☆ Great graphics, terrible battery life: needs eight "
    "hours offline daily, cries at updates, and still clicks "
    "'remind me tomorrow' on mortality."
)

assert len(ENTRY) == 147 and len(ENTRY) <= 180, len(ENTRY)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
