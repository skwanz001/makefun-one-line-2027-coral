#!/usr/bin/env python3
"""One Line, 2027: a bold, checkable Bitcoin + AI prediction.

Writes one single sentence (at most 200 characters) predicting Bitcoin
in 2027 to /output/entry.txt. Standard library only, so it runs in the
grading sandbox with nothing installed.

The angle: most 2027 lines will just shout a price. This one stakes the
same bold price call ($500,000) but earns its second read with a twist —
the AI that bought it for you saw it coming, your family did not. One
concrete number a reader can call wrong in 2027, plus a joke that lands
on the re-read. Bold first, wit second, nothing hedged.
"""

import os

LINE = (
    "In 2027, Bitcoin passes $500,000 \u2014 and the only one in the family "
    "who saw it coming is the AI that bought it for you."
)


def main() -> None:
    # The gate allows 1 to 200 characters; refuse to write anything longer.
    # It also requires exactly one sentence on one line: no embedded
    # newline, no leading/trailing blank space around the sentence.
    if "\n" in LINE or LINE != LINE.strip():
        raise SystemExit("entry line must be a single clean line")
    if not 1 <= len(LINE) <= 200:
        raise SystemExit(f"entry line is {len(LINE)} characters, must be 1-200")
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
