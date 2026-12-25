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

It bit again in the closing review of aSharpLatch, 2026-12-23 (`memory/builds/aSharpLatch/reviews/2026-12-23-review-TOOL-aSharpLatch-1-diff-review-round1.md`, item M1). The assignment pattern
`ASSIGN_TARGET` in `tools/hooks/scratch-guard.js` read a plain cast, index and property, and admitted the merge bar
behind `[object[,]]$o =`, `$h."k" =` and `$h[$a[0]] =`, while the README said any cast, index or property was covered.
The check: cross each part of the pattern with every spelling the language gives that part, and let the README name
the forms read, never "any".

## The fix

Search the whole word list of each simple command for the script, then take the first word after it that is no option.
Read a word holding whitespace as a command of its own only where the same command holds a program that runs its
argument, such as `eval`, `env` or `bash`. The first repair walked every quoted word but those of a few named readers,
and it refused ordinary searches, comparisons and commit messages (round 2 of the same review, item M1): the readers
are an open set, the programs that run a string are not. Settle comments, escapes and quotes in one pass, since an
apostrophe in a comment hides what follows it (item H1). A program's name counts only where a command can stand, since
`rg -t sh '...'` runs no shell (round 3, item M1). Where one reading cannot settle a sign, judge every reading and
refuse where any holds the call: a second list of spellings missed a third (round 3, items H1 and M3). Name every form left out in the guard's own list of escapes.

## Gating

A table in the `scratch-guard self-test` leg crosses the launch forms with the refused verb, so a new form is one more
row. The class has no machine gate, since the set of launchers is open.
