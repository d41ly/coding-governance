---
name: one-raising-case-ends-the-whole-run
description: a run-all loop names the exception types it survives, so the first case to raise any other type ends the run in a traceback, and the cases after it and the count line never print
kind: class
universal: false
cause: logic
language: python
platform: any
from: 2026-12-19-review-TOOL-dWellOiledMachine-994-closing-diff-round2#L1
---

# One raising case ends the whole run

## Symptom

A fixture or suite walks every case in one loop and catches a short tuple of exception types around each. A case
raises a type the tuple does not name, often `ValueError` from a `text.index` whose marker is gone, and the traceback
ends the process. The cases after it never run, and the count line the docstring promises never prints. The run still
exits non-zero, so nothing passes falsely. What is lost is the diagnosis: one fault hides every other verdict.

## Where it bit

`tools/memory-tree/door_fixture.py` gained a bare run over every case, and its loop caught `OSError`, `LookupError`
and `subprocess.SubprocessError`. Two of its cases read the `gov_ref_sh` block with `text.index`, and `ValueError` is
not a `LookupError`. Round 2 of the closing diff review of dWellOiledMachine found it as L1
(`memory/builds/dWellOiledMachine/reviews/2026-12-19-review-TOOL-dWellOiledMachine-994-closing-diff-round2.md`).

## The fix

A loop that runs every case catches `Exception` for each one, prints the case as raised with its type, counts it
missed, and goes on. `KeyboardInterrupt` is no `Exception` and still ends the run. Adding the one type that was seen
leaves the next unnamed type to end the run.

The door fixture's `raised-case` is the arm: it runs two raising cases and one sound one through the shipped loop, and
misses where the sound one or the count line does not print. No machine gate reads the loops of other fixtures, so for
those this record is the checklist entry.
