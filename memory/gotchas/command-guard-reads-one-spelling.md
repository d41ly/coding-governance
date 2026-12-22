---
name: command-guard-reads-one-spelling
description: a guard on a command line matches the verb at one position after one head, and the ordinary launch forms beside it pass
kind: class
universal: false
cause: logic
language: any
platform: any
from: 2026-12-22-review-TOOL-aCountedHours-25-diff-review-round1#3
---

# The command guard reads one spelling

## Symptom

A guard refuses a command by comparing a fixed word position after a fixed program name. The same command behind an
option word, a launcher, a variable assignment, `eval` or a module switch has its verb elsewhere, and passes. None of
these is evasion: capturing output in a variable is ordinary work.

## The instance

The closing review of units 25 to 27, round 1, item H2: `checkFrameCaller` in `tools/hooks/scratch-guard.js` compared
`argv[1]` with `frame` where the head was `handoff.py`. A `--`, a PowerShell assignment, `uv run`, `xargs`, `eval` and
`python -m handoff` were each admitted.

## The fix

Search the whole word list of each simple command for the script, then take the first word after it that is no option.
Read a word holding whitespace as a command of its own, except under a known reader such as `grep`. Name every form left
out in the guard's own list of escapes.

## Gating

A table in the `scratch-guard self-test` leg crosses the launch forms with the refused verb, so a new form is one more
row. The class has no machine gate, since the set of launchers is open.
