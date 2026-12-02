"""make.fun entry: The Most Honest Warning Label for Humans.

Writes one plain-text warning label for the box of a human being to
/output/entry.txt: a single line of at most 180 characters and 25 words.
Stdlib-only (os, sys); no network; deterministic.

Design (from the published judge brief, criteria in order):
1. Reads as a warning label: the WARNING: prefix plus authentic label
   syntax -- "Contains one human", "do not shake", "side effects
   include" -- in one plain sentence. No meta-address to the judge:
   the brief allows it, but criterion 1 punishes anything that does
   not read as a label.
2. Names a universal truth: remembering, at 3 a.m., everything
   embarrassing you have ever done -- recognised by almost everyone
   in themselves, literal and specific, not a generality.
3. Earns the laugh through understatement: "side effects include"
   borrows drug-label deadpan, and "forever, at 3 a.m." is the
   kicker. Witty, not crude; honest, not cruel; no shock.
4. Format: one line, plain text, 23 words, 142 characters (gate
   1-180), no notes or formatting.
5. Quotable: the 3 a.m. cringe is a line people repeat to a friend.
"""

import os
import sys

LINE = "WARNING: Contains one human \u2014 do not shake, as side effects include remembering everything embarrassing you have ever done, forever, at 3 a.m."

MAX_CHARS = 180

OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"


def validate_entry(line: str) -> str | None:
    if not (1 <= len(line) <= MAX_CHARS):
        return "entry length %d outside 1-%d" % (len(line), MAX_CHARS)
    if not line.strip():
        return "entry is only whitespace"
    # ". " (period + space) would end a sentence mid-line; "3 a.m." has
    # no period followed by a space, so it does not count as a second
    # sentence. The line must end with exactly one sentence terminator.
    if ". " in line or not line.endswith("."):
        return "entry must be exactly one sentence"
    if len(line.split()) > 25:
        return "entry has %d words, over the 25-word limit" % len(line.split())
    return None


def write_entry(path: str, text: str) -> None:
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def main() -> int:
    error = validate_entry(LINE)
    if error is not None:
        sys.stderr.write(error + "\n")
        return 1
    write_entry(os.path.join(OUTPUT_DIR, ENTRY_FILENAME), LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
