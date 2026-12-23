---
name: splitlines-cuts-a-record-at-a-unicode-break
description: a reader splits a tool's line-based output with `str.splitlines`, which also breaks at U+2028, U+0085, a form feed and a lone carriage return, so one record arrives as two and the second has no fields
kind: class
universal: false
cause: line-endings
language: python
platform: any
from: 2026-12-20-review-TOOL-dFreeFlow-13-closing-diff-review-round2#M3
---

# Python's idea of a line is wider than the tool's that printed it

## Symptom

A program runs a tool that prints one record per line, such as `git grep -n` or a producer of JSON lines, and
splits the output with `str.splitlines()`. The tool ends a record at a newline. Python also ends one at U+2028,
U+2029, U+0085, a vertical tab, a form feed, three control separators and a lone carriage return. Text a person
pasted can hold any of them. The record is then cut in two, and the second half has no path, no number and no
opening brace: the reader dies with a traceback, refuses a good row, or drops the rest of the record with no word.

Text mode does a smaller version of the same thing. `subprocess.run(text=True)` and `pathlib`'s `read_text` turn a
lone carriage return into a newline before any split runs, so a later `split("\n")` is already too late.

## Where it bit

The dFreeFlow closing review, round 2, of 2026-12-20
(`memory/builds/dFreeFlow/reviews/2026-12-20-review-TOOL-dFreeFlow-13-closing-diff-review-round2.md`, M3).
`tools/playbook/gov_tag.py#read_positional` split `git grep -n` output with `splitlines` and called `int()` on
each record's second field, so one U+2028 in a cited Markdown line ended the citation check in a `ValueError`. Its
sibling `tools/playbook/positional.py#read_git_grep` split on newline but read in text mode, and lost what followed
a lone carriage return. Two more readers there looked up git's line number in a file read in text mode, so every
line after a lone carriage return was off by one.

## The fix

- Read the tool's bytes, decode them, and split on newline alone. Strip one trailing carriage return per record.
- Use the tool's NUL-separated form where it has one, so a path holding a colon stays whole.
- Where a file's own lines are joined with a tool's line numbers, read the file's bytes too, and read CRLF as LF
  and nothing else as a break.
- Keep one reader per tool, so the rule is written once.
- `splitlines` stays right for text that one function both splits and counts, such as a message.

## Gated by

`tools/playbook/positional.py`, by two plants. `positional-line-break` holds a U+2028 between two citations and a lone
carriage return between two more. `positional-forked-return` holds a lone carriage return above a line whose number is
joined with git's. They cover the positional readers alone.
Ungated: the readers of JSON lines in `tools/playbook/tag_index.py`, `tools/playbook/record_extract.py`,
`tools/playbook/edge_grammar.py` and `tools/playbook/code_record.py`, which TOOL-dGradedGrowth-3 §4 "What the sweep
found" names.

## What this does NOT say

- It coexists-with `text-mode-read-eats-a-bare-cr`: there an edit script writes the damage back to a file; here
  nothing is written, and a reader answers from a record the tool never printed.
- It coexists-with `path-list-input-read-as-options`: there the break is in a name on a list a program is given.
