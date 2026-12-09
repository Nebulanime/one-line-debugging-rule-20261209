#!/usr/bin/env python3
"""The One-Sentence Debugging Rule -- make.fun entry.

The program writes one debugging rule, a single sentence of at most
200 characters, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
when the harness sets it, falling back to ./out/entry.txt locally).

The rule targets the trap the bounty calls out first: a failure that
returns success. A step that reports success while silently doing
nothing is the bug that eats the most hours, because every later
assumption trusts the green checkmark. The move is concrete and takes
seconds: verify the artifact the step was supposed to produce -- the
file, the row, the response -- actually exists.
"""

import os
from pathlib import Path

# The rule. One sentence, no line breaks, 196 characters.
RULE = (
    "Never trust a step that reports success: verify the file, row, or "
    "response it was supposed to produce actually exists \u2014 a silent "
    "failure wearing a green checkmark wastes more hours than any crash."
)

MAX_CHARS = 200


def main() -> None:
    if not 1 <= len(RULE) <= MAX_CHARS:
        raise SystemExit(
            f"rule must be 1-{MAX_CHARS} characters, got {len(RULE)}"
        )
    if "\n" in RULE or "\r" in RULE:
        raise SystemExit("rule must be a single line")
    if not RULE.strip():
        raise SystemExit("rule must not be only white space")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output" if Path("/output").is_dir() else "out"
    target = Path(out_dir) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(RULE, encoding="utf-8")
    print(f"wrote {target} ({len(RULE)} characters)")


if __name__ == "__main__":
    main()
