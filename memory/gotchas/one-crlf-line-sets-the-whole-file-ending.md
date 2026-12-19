---
name: one-crlf-line-sets-the-whole-file-ending
description: a writer that detects CRLF anywhere in a file and rewrites every line with it turns a mixed-ending file into a whole-file rewrite while promising to touch two lines
kind: class
universal: false
cause: line-endings
language: python
platform: any
from: 2026-12-14-review-TOOL-dQuickFold-1-closing-diff-review-round1#4
---

# One CRLF line sets the whole file's ending

## Symptom

A writer promises to change a few lines of a text file and keep the file's own line ending. It
tests `"\r\n" in raw`, normalises the text to LF, edits it, and on the way out replaces every `\n`
with `\r\n` when the test held. A file holding both endings comes back with every LF-only line
rewritten as CRLF: the diff of the working tree is the whole file, not the lines the writer meant.

## Why

"The file's line ending" assumes a file has one. A file edited by two tools, or by one that wrote a
single line from a CRLF clipboard, has two, and a boolean read off the whole text cannot hold that.
A repository with `* text=auto` normalises the committed blob, so the damage shows only in the
working tree, or in an adopter repository without that attribute, where nobody looks for it.

## Where it bit

dQuickFold's closing diff review, round 1, id 4: `write_spec_fold` in
`tools/memory-tree/build_records.py` set `crlf = "\r\n" in raw` and wrote
`out.replace("\n", "\r\n")`, breaking its own promise to write no other byte. TOOL-dQuickFold-5 kept
each line's ending beside it: the header keeps its own, and each inserted line takes the ending of
the line it follows.

## The rule

**Keep line endings per line.** Split on `\n`, hold each part's trailing `\r` as that line's ending,
give an inserted line the ending of its neighbour, and join the lines back with their own endings.
Never derive one ending for the whole file from a substring test.

## Gate

The `mixed-ending` case of `python tools/memory-tree/build_records.py --fixture --plant fold`: a
spec whose header line alone ends in CRLF is folded, and the result must equal the input byte for
byte except the header, which keeps its CRLF, and the entry lines, which end in LF. Gated by
`tools/memory-tree/check-memory-hygiene.test.sh`, the `memory-hygiene self-test` leg's suite, which
runs that plant and hits its `PASS fold refusals` line.
