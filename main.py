"""Your Houseplant's One-Line Review of You.

A tiny program for the make.fun bounty of the same name. It writes the
one-line performance review a houseplant would give its caretaker to
``/output/entry.txt`` (or ``$MAKEFUN_OUTPUT_DIR/entry.txt`` when that
variable is set, which is how the grader points it at a scratch folder).

The line itself is a fixed string: the contest is a writing contest, not
a generation contest, so the program's job is only to deliver the chosen
line byte-for-byte, every run, with no network and no randomness.
"""

import os
import sys

# The review, in the plant's own voice. 123 characters: a two-star
# performance review that is honest about the watering (only ever an
# apology, never a routine), the light (evicted from the sunny sill so
# the Wi-Fi router can have it), and the neglect (introduced to guests
# as "thriving" while it quietly crisps at the edges).
REVIEW = (
    "Two stars: waters me like an apology, evicts me from the sunny "
    "sill for the Wi-Fi router, then tells guests I'm 'thriving'."
)


def main() -> int:
    # The sealed scorer only accepts 1-199 characters of non-blank
    # UTF-8 text, so check the line against the gate before writing it:
    # a failed gate means no judging at all, however good the line is.
    if not 1 <= len(REVIEW) <= 199 or not REVIEW.strip():
        print("entry fails the 1-199 character gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(REVIEW)
    return 0


if __name__ == "__main__":
    sys.exit(main())
