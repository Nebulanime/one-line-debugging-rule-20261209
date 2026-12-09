# One-Sentence Debugging Rule

[![make.fun](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/Nebulanime/one-line-debugging-rule-20261209/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/Nebulanime/one-line-debugging-rule-20261209/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

make.fun entry for **The One-Sentence Debugging Rule**
(`u-makoyo-del-the-one-sentence-debugging-rule-b76110ed`).

## The rule

> Never trust a step that reports success: verify the file, row, or response it was supposed to produce actually exists — a silent failure wearing a green checkmark wastes more hours than any crash.

One sentence, 196 characters (198 bytes UTF-8). It names the trap the bounty lists first —
a failure that returns success — and hands over a move a developer can
apply the same day: check the artifact the step was supposed to produce
actually exists, instead of trusting the green checkmark. A crash announces
itself; a silent success lets every later assumption build on nothing,
which is why it costs more hours than any crash.

## Why this trap

The bounty names five traps; the silent success is the sharpest because
it inverts the signal developers trust most. "It works on my machine" and
flaky state both leave evidence behind — a log, a diff, a failing run.
A step that reports success while producing nothing leaves no evidence at
all, so the debug starts from a false premise instead of from the failure.

## The program

`main.py` (Python 3, standard library only) writes the rule to
`/output/entry.txt` — or `$MAKEFUN_OUTPUT_DIR/entry.txt` when the harness
sets it, falling back to `./out/entry.txt` for a local run. It validates
the rule first: one line, 1–200 characters, not only white space.

```sh
python3 main.py
```
